// Usage: node check_explorer.cjs /path/to/playwright /path/to/chrome-or-edge /path/to/package-explorer.html
const { pathToFileURL } = require('node:url');
const path = require('node:path');
const [library, executablePath, file] = process.argv.slice(2);
const {chromium} = require(library);
(async () => {
  const browser = await chromium.launch({executablePath, headless:true});
  try {
    const page = await browser.newPage({viewport:{width:375,height:700}});
    const errors=[];page.on('pageerror',e=>errors.push(e.message));
    await page.goto(pathToFileURL(path.resolve(file)).href);
    const result = await page.evaluate(() => {
      let checked=0,links=0;
      for(const [method,records] of Object.entries(models)){
        objective.value=method;objective.dispatchEvent(new Event('change'));
        for(const [key,row] of Object.entries(records)){
          go(key);
          if(!mount.querySelector('h2').textContent.endsWith(key.split('').join('.')))throw Error(key);
          if(!mount.querySelector('p').textContent.startsWith(fmt(row[0])))throw Error(key+' count');
          if(mount.querySelector('a').textContent!==nodes[row[1]][0])throw Error(key+' gateway');
          for(const a of mount.querySelectorAll('a')){if(!a.href.includes('40e56bab026552e089d7afcfeff08d2defb9c005/src/')||!/#L\d+$/.test(a.href))throw Error(a.href);links++;}
          if(key.length<3&&mount.querySelectorAll('table tr').length!==6)throw Error(key+' child count');
          checked++;
        }
      }
      go('1');mount.querySelector('table button').click();if(path!=='11')throw Error('child control');
      crumb.querySelector('button').click();if(path!=='1')throw Error('breadcrumb control');
      target.value='5';target.dispatchEvent(new Event('change'));if(path!=='5')throw Error('select');
      return {checked,links,horizontalOverflow:document.documentElement.scrollWidth>innerWidth};
    });
    if(errors.length||result.horizontalOverflow)throw Error(JSON.stringify({errors,result}));
    console.log(JSON.stringify(result));
  } finally { await browser.close(); }
})().catch(e=>{console.error(e);process.exitCode=1});
