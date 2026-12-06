// Render every Markdown page, math expression and Mermaid diagram in Chromium.
import fs from 'node:fs';
import path from 'node:path';
import http from 'node:http';
import {execFileSync} from 'node:child_process';
import MarkdownIt from 'markdown-it';
import texmath from 'markdown-it-texmath';
import katex from 'katex';
import {chromium} from 'playwright';

const root = process.cwd();
const out = process.env.DOCS_REPORT_DIR || path.join(root, '.docs-report');
fs.mkdirSync(out, {recursive:true});
const files = [...new Set(execFileSync('git', ['ls-files','--cached','--others','--exclude-standard','--','*.md'], {encoding:'utf8'}).trim().split('\n').filter(Boolean))].sort();
const errors = [];
const md = new MarkdownIt({html:true,linkify:true}).use(texmath, {engine:katex, delimiters:'dollars', katexOptions:{throwOnError:false, strict:'ignore'}});
const slug = s => s.toLowerCase().replace(/<[^>]*>/g,'').replace(/[^\p{L}\p{N}_\s-]/gu,'').replace(/ /g,'-');
const documents = new Map();
for (const file of files) {
  const source = fs.readFileSync(path.join(root,file),'utf8');
  const tokens = md.parse(source,{});
  const anchors = new Set(); const seen = new Map();
  const links = []; const diagrams=[];
  let h1=0;
  for (let i=0;i<tokens.length;i++) {
    const t=tokens[i];
    if (t.type==='heading_open') {
      if (t.tag==='h1') h1++;
      const base=slug(tokens[i+1].content); const n=seen.get(base)||0;seen.set(base,n+1);
      const id=base+(n?'-'+n:'');anchors.add(id);t.attrSet('id',id);
    }
    if (t.type==='fence' && t.info.trim()==='mermaid') diagrams.push(t.content);
    for(const x of t.children||[]) {
      if(x.type==='link_open') links.push(x.attrGet('href'));
      if(x.type==='html_inline') for(const m of x.content.matchAll(/\bid=["']([^"']+)["']/g)) anchors.add(m[1]);
    }
    if(t.type==='html_block') for(const m of t.content.matchAll(/\bid=["']([^"']+)["']/g)) anchors.add(m[1]);
  }
  if(h1!==1) errors.push({file,error:`Expected one H1; found ${h1}`});
  let html=md.renderer.render(tokens,md.options,{});
  html=html.replace(/<pre><code class="language-mermaid">([\s\S]*?)<\/code><\/pre>/g, (_,s)=>`<pre class="mermaid">${s}</pre>`);
  if(html.includes('katex-error')||html.includes('texerror'))errors.push({file,error:'Invalid math expression'});
  documents.set(file,{source,html,anchors,links,diagrams});
}
let linkCount=0;
for(const [file,doc] of documents) for(const href of doc.links) {
  if(!href || /^(https?:|mailto:|data:)/i.test(href))continue;
  linkCount++;
  const [relative,fragment]=href.split('#');
  let target=path.resolve(root,path.dirname(file),decodeURIComponent(relative||path.basename(file)));
  if(!relative)target=path.resolve(root,file);
  if(!target.startsWith(root+path.sep)) {errors.push({file,href,error:'Link escapes repo'});continue;}
  if(!fs.existsSync(target)){errors.push({file,href,error:'Missing relative target'});continue;}
  if(fs.statSync(target).isDirectory() && fs.existsSync(path.join(target,'README.md')))target=path.join(target,'README.md');
  const key=path.relative(root,target);
  if(fragment && documents.has(key) && !documents.get(key).anchors.has(decodeURIComponent(fragment)))errors.push({file,href,error:'Missing fragment anchor'});
}
const server=http.createServer((req,res)=>{
  const p=path.resolve(root,'.'+decodeURIComponent(new URL(req.url,'http://localhost').pathname));
  if(!p.startsWith(root+path.sep)||!fs.existsSync(p)||fs.statSync(p).isDirectory()){res.writeHead(404);res.end();return;}
  res.setHeader('Access-Control-Allow-Origin','*');
  const ext=path.extname(p);res.setHeader('Content-Type',({'.js':'application/javascript','.mjs':'application/javascript','.css':'text/css','.woff2':'font/woff2','.woff':'font/woff','.ttf':'font/ttf'})[ext]||'application/octet-stream');fs.createReadStream(p).pipe(res);
});
await new Promise(resolve=>server.listen(0,'127.0.0.1',resolve));
const base=`http://127.0.0.1:${server.address().port}`;
const browser=await chromium.launch({headless:true,args:['--no-sandbox']});
const page=await browser.newPage();
let views=0;let diagramCount=0;
try {
 for(const [file,doc] of documents) {
  await page.setContent(`<!doctype html><html><head><base href="${base}/"><link rel="stylesheet" href="node_modules/github-markdown-css/github-markdown-light.css"><link rel="stylesheet" href="node_modules/katex/dist/katex.min.css"><style>body{margin:0;background:#fff}.markdown-body{box-sizing:border-box;max-width:980px;margin:auto;padding:40px}pre.mermaid{background:white;text-align:center}pre.mermaid svg{height:auto;max-width:100%}.markdown-body table{display:block;overflow-x:auto}.katex-display{overflow:auto;padding:8px 0}@media(max-width:600px){.markdown-body{padding:20px 16px}}</style></head><body><article class="markdown-body">${doc.html}</article></body></html>`);
  const diagramErrors=await page.evaluate(async ({base})=>{
    const {default:mermaid}=await import(base+'/node_modules/mermaid/dist/mermaid.esm.min.mjs');
    mermaid.initialize({startOnLoad:false,securityLevel:'strict',theme:'default',flowchart:{htmlLabels:true}});
    const errors=[];
    for(const [i,el] of [...document.querySelectorAll('.mermaid')].entries()){
      try{const code=el.textContent;await mermaid.parse(code);const result=await mermaid.render('diagram'+i,code);el.innerHTML=result.svg;}catch(e){errors.push(String(e.message));}
    }
    return errors;
  },{base});
  for(const error of diagramErrors)errors.push({file,error:'Mermaid: '+error});
  diagramCount+=doc.diagrams.length;
  for(const width of [1280,390]) {
    await page.setViewportSize({width,height:900});
    await page.evaluate(()=>document.fonts.ready);
    const state=await page.evaluate(()=>({overflow:document.documentElement.scrollWidth>innerWidth+2,mathErrors:document.querySelectorAll('.katex-error,.texerror').length,svgs:document.querySelectorAll('.mermaid svg').length}));
    if(state.overflow)errors.push({file,width,error:'Whole-page horizontal overflow'});
    if(state.mathErrors)errors.push({file,width,error:'Rendered math errors'});
    if(state.svgs!==doc.diagrams.length)errors.push({file,width,error:'Missing rendered Mermaid SVG'});
    views++;
    if(['README.md','Mathematics/04-Linear-Algebra/README.md','Biology/06-Protein/README.md','Daily/LATEST.md'].includes(file))await page.screenshot({path:path.join(out,file.replaceAll('/','_')+'-'+width+'.png'),fullPage:true});
  }
 }
} finally {await browser.close();server.close();}
const report={files:files.length,manifest:files,diagrams:diagramCount,localLinks:linkCount,views,errors};
fs.writeFileSync(path.join(out,'report.json'),JSON.stringify(report,null,2)+'\n');
console.log(JSON.stringify({...report,manifest:undefined},null,2));
if(errors.length)process.exitCode=1;
