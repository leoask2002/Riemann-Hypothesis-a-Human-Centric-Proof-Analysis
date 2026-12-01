"""Package one finished PDF as independently downloadable, checksum-verified ZIPs."""
import argparse
import hashlib
import json
import math
import os
import shutil
from pathlib import Path
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parent
OUT = ROOT / ".build" / "distribution"
PDF = ROOT.parent / "proof-comprehension-iteration-5.pdf"
MAX_SEGMENT = 17_500_000

ASSEMBLY = '''"""Join the numbered PDFs segments and verify the individual and final SHA-256 hashes."""
from hashlib import sha256
import json
import os
from pathlib import Path
import sys
import tempfile
from zipfile import ZipFile


def digest(path):
    value = sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024*1024), b""):
            value.update(chunk)
    return value.hexdigest()


def assemble(first, folder):
    with ZipFile(first) as source:
        manifest = json.loads(source.read("manifest.json"))
    target = folder / manifest["pdf"]
    if target.exists():
        if digest(target) == manifest["sha256"]:
            print("Already assembled and verified:", target)
            return target
        raise ValueError("The output filename already exists with a different checksum: " + str(target))
    missing = [part["zip"] for part in manifest["parts"] if not (folder / part["zip"]).is_file()]
    if missing:
        raise ValueError("Save these ZIPs in the same folder: " + ", ".join(missing))
    with tempfile.NamedTemporaryFile(prefix="assembling-", suffix=".tmp", dir=folder, delete=False) as handle:
        interim = Path(handle.name)
    try:
        full = sha256()
        with interim.open("wb") as output:
            for part in manifest["parts"]:
                h = sha256()
                count = 0
                with ZipFile(folder / part["zip"]) as volume, volume.open(part["segment"]) as source:
                    for chunk in iter(lambda: source.read(1024*1024), b""):
                        output.write(chunk)
                        full.update(chunk)
                        h.update(chunk)
                        count += len(chunk)
                if count != part["bytes"] or h.hexdigest() != part["sha256"]:
                    raise ValueError("Checksum mismatch in " + part["zip"])
        if interim.stat().st_size != manifest["bytes"] or full.hexdigest() != manifest["sha256"]:
            raise ValueError("The final PDF failed its checksum")
        # Publish a complete file, preserving any pre-existing output.
        try:
            if os.name == "nt":
                os.rename(interim, target)
            else:
                os.link(interim, target)
        except FileExistsError:
            if digest(target) != manifest["sha256"]:
                raise
        if digest(target) != manifest["sha256"]:
            raise ValueError("The saved PDF failed its checksum")
        print("Verified", target, manifest["sha256"])
        return target
    finally:
        interim.unlink(missing_ok=True)


if __name__ == "__main__":
    first = Path(sys.argv[0]).resolve()
    try:
        assemble(first, first.parent)
    except Exception as err:
        sys.exit(str(err))
'''


POWERSHELL = r"""
$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.IO.Compression.FileSystem
function Digest($p) {
    $s=[IO.File]::OpenRead($p)
    $h=[Security.Cryptography.SHA256]::Create()
    try { [BitConverter]::ToString($h.ComputeHash($s)).Replace('-','') } finally { $s.Dispose(); $h.Dispose() }
}
$folder=(Get-Location).Path
$first=[IO.Compression.ZipFile]::OpenRead((Join-Path $folder '{first}'))
try {
    $rd=New-Object IO.StreamReader($first.GetEntry('manifest.json').Open())
    try { $manifest=ConvertFrom-Json $rd.ReadToEnd() } finally { $rd.Dispose() }
} finally { $first.Dispose() }
$dest=Join-Path $folder $manifest.pdf
if (Test-Path -LiteralPath $dest) {
    if ((Digest $dest) -eq $manifest.sha256) { Write-Output "PDF already assembled and verified."; exit 0 }
    throw "A different file already has the output name."
}
foreach ($part in $manifest.parts) {
    if (-not (Test-Path -LiteralPath (Join-Path $folder $part.zip))) { throw "Missing $($part.zip). Save all the ZIPs together." }
}
$temp=Join-Path $folder ([Guid]::NewGuid().ToString()+'.tmp')
try {
    $out=[IO.File]::Open($temp,[IO.FileMode]::CreateNew)
    try {
        foreach ($part in $manifest.parts) {
            $volume=[IO.Compression.ZipFile]::OpenRead((Join-Path $folder $part.zip))
            try {
                $entry=$volume.GetEntry($part.segment)
                if ($null -eq $entry -or $entry.Length -ne $part.bytes) { throw "Wrong length in $($part.zip)." }
                $hash=[Security.Cryptography.SHA256]::Create()
                $src=$entry.Open()
                try { $actual=[BitConverter]::ToString($hash.ComputeHash($src)).Replace('-','') } finally { $src.Dispose(); $hash.Dispose() }
                if ($actual -ne $part.sha256) { throw "Failed checksum in $($part.zip)." }
                $src=$entry.Open()
                try { $src.CopyTo($out) } finally { $src.Dispose() }
            } finally { $volume.Dispose() }
        }
    } finally { $out.Dispose() }
    if ((Get-Item -LiteralPath $temp).Length -ne $manifest.bytes -or (Digest $temp) -ne $manifest.sha256) { throw 'The PDF failed its final checksum.' }
    [IO.File]::Move($temp,$dest)
    Write-Output "Verified $dest"
    Write-Output $manifest.sha256
} finally { if ([IO.File]::Exists($temp)) { [IO.File]::Delete($temp) } }
"""

# A scoped upload ticket is sent only through raw terminal input. Each ticket
# permits one POST and is never included in the process command line or output.
UPLOADER = r"""
const fs = require("node:fs");
const path = require("node:path");
async function main() {
    const requested = Number(process.argv[2]);
    if (!Number.isInteger(requested) || requested < 1 || requested > 35) throw Error("Invalid batch size");
    const dir = __dirname;
    const allowed = new Set(JSON.parse(fs.readFileSync(path.join(dir, "receipt.json"))).volumes.map(p => p.zip));
    if (!process.stdin.isTTY) throw Error("A private terminal is required");
    process.stdin.setRawMode(true);
    process.stdin.setEncoding("utf8");
    process.stdin.resume();
    let buffer = "";
    const rows = [];
    const ready = new Promise(resolve => {
        process.stdin.on("data", chunk => {
            for (const c of chunk) {
                if (c === "\r" || c === "\n") {
                    if (!buffer) continue;
                    rows.push(JSON.parse(buffer));
                    buffer = "";
                    if (rows.length === requested) resolve();
                } else if (c.charCodeAt(0) >= 32) buffer += c;
            }
        });
    });
    console.log("READY");
    await ready;
    process.stdin.pause();
    process.stdin.unref();
    async function post(row) {
        const u = new URL(row.url);
        const match = u.pathname.match(/^\/v1\/mcp\/file_uploads\/([\da-f-]+)\/send$/i);
        if (u.origin !== "https://api.notion.com" || !match || !allowed.has(row.name)) throw Error("Invalid upload scope");
        const bytes = fs.readFileSync(path.join(dir, row.name));
        if (bytes.length > 18_000_000) throw Error("Volume exceeds size limit");
        const form = new FormData();
        form.append("file",new Blob([bytes],{type:"application/zip"}), row.name);
        try {
            const response = await fetch(u, {method:"POST",headers:row.headers,body:form,redirect:"error"});
            const body = await response.json().catch(()=>({}));
            const keys = [body, body.data, body.result].filter(Boolean);
            const source = keys.map(data=>data.markdown_source).find(s=>typeof s==="string" && !s.includes("?"));
            const suggestion = keys.map(data=>data.suggested_markdown).find(s=>typeof s==="string" && !s.includes("?"));
            console.log(JSON.stringify({name:row.name,id:match[1],status:response.status,
                source:source || null, suggested:suggestion || null,
                code: response.ok ? null : String(body.code || "upload_failed").slice(0,70)}));
        } catch (error) {
            console.log(JSON.stringify({name:row.name,id:match[1],status:0,code:error.cause?.code || error.name}));
        }
    }
    async function worker() {
        while (rows.length) await post(rows.shift());
    }
    await Promise.all(Array.from({length:Math.min(3,rows.length)},worker));
}
main().catch(error=>{console.error(error.message);process.exitCode=1});
"""


def digest(file):
    with file.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def windows_cmd(first):
    # The only PowerShell interpolation at runtime is the reader's local path.
    # Each command runs directly, requiring no local script execution setting.
    script = POWERSHELL.replace("{first}",first)
    import base64
    encoded = base64.b64encode(script.encode("utf-16le")).decode("ascii")
    command = f'@echo off\r\nsetlocal\r\npushd "%~dp0"\r\npowershell.exe -NoProfile -EncodedCommand {encoded}\r\nset "RC=%ERRORLEVEL%"\r\npopd\r\necho.\r\npause\r\nexit /b %RC%\r\n'
    if len(command.splitlines()[3]) > 8190:
        raise ValueError("Windows command is too long")
    return command.encode("ascii")


def build(pdf, folder, limit=MAX_SEGMENT):
    folder.mkdir(parents=True,exist_ok=True)
    if not pdf.is_file() or not pdf.stat().st_size:
        raise ValueError("Missing final PDF")
    size=pdf.stat().st_size
    total=math.ceil(size/limit)
    entries=[]
    full=hashlib.sha256()
    with pdf.open("rb") as source:
        for i in range(1,total+1):
            part=source.read(limit)
            full.update(part)
            entries.append(dict(zip=f"RH-edition-5-{i:02d}-of-{total:02d}.zip",segment=f"volume-{i:02d}.bin",
                bytes=len(part),sha256=hashlib.sha256(part).hexdigest()))
    manifest=dict(pdf=pdf.name,bytes=size,sha256=full.hexdigest(),parts=entries)
    packed=(json.dumps(manifest,indent=2)+"\n").encode()
    first=entries[0]["zip"]
    win=windows_cmd(first)
    readme=f"""From prime-sum windows to the critical line | Fifth edition

1. Save all {total} numbered ZIPs in the same folder, keeping their names.
2. From that folder, run: python {first}
   On Windows use: py -3 {first}
   Without Python, copy Assemble-PDF.cmd from the first ZIP into the folder
   containing all the ZIPs and double-click it. The .cmd uses Windows
   PowerShell and .NET. Assemble-PDF.ps1 contains the same script in plain text.

The assembler checks every segment and writes {pdf.name}.
Final size (bytes): {size}
Final SHA-256: {manifest['sha256']}
"""
    receipt=[]
    with pdf.open("rb") as source:
        for entry in entries:
            segment=source.read(limit)
            if hashlib.sha256(segment).hexdigest()!=entry["sha256"]:
                raise ValueError("Input PDF changed during packaging")
            target=folder/entry["zip"]
            with zipfile.ZipFile(target.with_suffix(".partial"),"w") as z:
                for name,data in [(entry["segment"],segment),("manifest.json",packed),("README.txt",readme.encode()),
                                  ("__main__.py",ASSEMBLY.encode()),("Assemble-PDF.cmd",win),
                                  ("Assemble-PDF.ps1",POWERSHELL.replace("{first}",first).encode("utf-8-sig"))]:
                    member=zipfile.ZipInfo(name,date_time=(2026,11,25,0,0,0))
                    member.compress_type=zipfile.ZIP_STORED if name==entry["segment"] else zipfile.ZIP_DEFLATED
                    z.writestr(member,data)
            target.with_suffix(".partial").replace(target)
            if target.stat().st_size>18_000_000:
                raise ValueError("Volume exceeds 18 MB")
            receipt.append(dict(zip=target.name,bytes=target.stat().st_size,sha256=digest(target)))
    # Reconstruct only from the distribution files, exercising the shipped code.
    import runpy
    api=runpy.run_path(str(folder/first))
    with tempfile.TemporaryDirectory(dir=folder) as stage:
        dest=Path(stage)
        for item in receipt:
            shutil.copyfile(folder/item["zip"],dest/item["zip"])
        restored=api["assemble"](dest/first,dest)
        if digest(restored)!=manifest["sha256"]:
            raise ValueError("Round-trip discrepancy")
    (folder/"receipt.json").write_text(json.dumps(dict(pdf=pdf.name,bytes=size,sha256=manifest["sha256"],volumes=receipt),indent=2)+"\n",encoding="utf-8")
    (folder/"post.cjs").write_text(UPLOADER,encoding="utf-8")
    return manifest


if __name__=="__main__":
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--self-test",action="store_true")
    args=cli.parse_args()
    if args.self_test:
        OUT.mkdir(parents=True,exist_ok=True)
        with tempfile.TemporaryDirectory(dir=OUT) as t:
            loc=Path(t)
            source=loc/"proof-comprehension-iteration-5.pdf"
            source.write_bytes(bytes(range(256))*32)
            result=build(source,loc/"volumes",3072)
            print("Tested",len(result["parts"]),"parts")
            if os.name == "nt":
                import subprocess
                volumes=loc/"volumes"
                with zipfile.ZipFile(volumes/result["parts"][0]["zip"]) as z:
                    (volumes/"Assemble-PDF.cmd").write_bytes(z.read("Assemble-PDF.cmd"))
                process=subprocess.run(["cmd.exe","/d","/c","Assemble-PDF.cmd"],cwd=volumes,input=b"\r\n",
                    stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
                if process.returncode or digest(volumes/result["pdf"])!=result["sha256"]:
                    raise RuntimeError(process.stdout.decode(errors="replace")[-2000:])
                print("Windows command assembled and verified identical bytes")
    else:
        final=build(PDF,OUT)
        print(final["pdf"],final["bytes"],final["sha256"],len(final["parts"]))
