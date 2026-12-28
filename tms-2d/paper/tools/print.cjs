/* Endpoint paper. Adapted from tms-2d/tools/print_manuscript.cjs
   for the subproject with a local source and no external requests. */
const {pathToFileURL} = require("node:url")
const path = require("node:path")
const fs = require("node:fs")
const {chromium} = require(process.argv[2] || "playwright")
const folder = path.resolve(__dirname, "../review")
const name = process.argv[4] === "--supplement" ? "supplement" : "endpoint"
const source = pathToFileURL(path.join(folder, name+".html")).href

// Chromium's print backend writes a plain destination dictionary and page tree.
// Verify the tree order before relying on it for printed page numbers.
function pageMap(pdf) {
  const data = pdf.toString("latin1")
  const tree = new Map([...data.matchAll(/(\d+) 0 obj\s*<<\/Type \/Pages\b[^]*?\/Kids \[([^\]]+)\]/g)]
    .map(m=>[m[1], [...m[2].matchAll(/(\d+) 0 R/g)].map(t=>t[1])]))
  const root = data.match(/\/Type \/Catalog\s*\/Pages (\d+) 0 R/)[1]
  const ids = node=>tree.has(node) ? tree.get(node).flatMap(ids) : [node]
  const pages = ids(root)
  if(pages.length!==[...data.matchAll(/\/Type \/Page\b/g)].length) throw Error("Bad page order")
  const anchors = Object.fromEntries([...data.matchAll(/\/([\w:-]+) \[(\d+) 0 R \/XYZ /g)]
    .map(m=>[m[1],pages.indexOf(m[2])+1]))
  for(const [,id] of data.matchAll(/\/Dest \/([\w:-]+)/g)) {
    if(!anchors[id]) throw Error("Broken PDF link to "+id)
  }
  return anchors
}

async function printReview() {
  const browser = await chromium.launch({headless:true,executablePath:process.argv[3] || undefined})
  try {
    const page = await browser.newPage({viewport:{width:636, height:856}})
    await page.route("**/*", route => route.request().url() === source ? route.continue() : route.abort())
    await page.goto(source, {waitUntil:"load"})
    await page.emulateMedia({media:"print"})
    // At 96 dpi each margin includes 90px for paper and 6px for italic overhang.
    const report = await page.evaluate(async () => {
      await document.fonts.ready
      fit()
      const links = [...document.links].filter(a=>a.hash)
      const missing = links.filter(a=>!document.getElementById(a.hash.substring(1))).map(a=>a.hash)
      const equations = [...document.querySelectorAll('.expr')]
      const widths = equations.map((e,i)=>({i, id:e.parentNode.id, scale:parseFloat(e.style.fontSize||1),
        extra:e.scrollWidth-e.clientWidth, height:e.scrollHeight}))
      const overflows = [...document.querySelectorAll('p, .expr, .stmt, h2')].filter(
           e=>e.scrollWidth-e.clientWidth > 3).map(e=>[e.scrollWidth-e.clientWidth,e.innerText.slice(0,50)])
      return {links:links.length, missing, math:document.querySelectorAll('math').length,
        displays:equations.length, overflows, smallest:widths.sort((a,b)=>a.scale-b.scale).slice(0,7),
        largest:Math.max(...widths.map(w=>w.height))}
    })
    console.log(JSON.stringify(report))
    if(report.missing.length || !report.math || report.largest>855 || report.smallest[0].scale<0.84 || report.overflows.length) {
      throw new Error("Check links, mathematical rendering and print margins")
    }
    const print = ()=>page.pdf({preferCSSPageSize:true, printBackground:true, outline:true,
      tagged:true, displayHeaderFooter:false})
    const initial = pageMap(await print())
    const keys = await page.evaluate(anchors=>{
      const links = [...document.querySelectorAll("nav a")]
      return links.map(a=>{
        const id=a.hash.substring(1)
        if(!anchors[id]) throw Error("Unresolved contents entry "+id)
        const number=document.createElement("span")
        number.textContent=anchors[id]
        a.prepend(number)
        return id
      })
    },initial)
    const pdf = await print()
    const final = pageMap(pdf)
    if(keys.some(k=>initial[k]!==final[k])) throw Error("Contents changed the pagination")
    console.log("Printed sections",Object.fromEntries(keys.map(k=>[k,final[k]])))
    console.log("PASS  Linked PDF contents and",Object.keys(final).length,"named destinations")
    fs.writeFileSync(path.join(folder,name+".pdf"), pdf)
    const s = pdf.toString("latin1")
    console.log("PASS  PDF bytes",pdf.length,"pages",(s.match(/\/Type\s*\/Page\b/g)||[]).length)
  } finally { await browser.close() }
}
printReview().catch(err=>{console.error(err);process.exitCode=1})
