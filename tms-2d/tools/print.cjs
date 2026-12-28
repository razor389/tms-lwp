// Print only the local reader, with the network disabled.
const fs = require("node:fs")
const path = require("node:path")
const {pathToFileURL} = require("node:url")
const {chromium} = require(process.argv[2] || "playwright")
const output = path.resolve(__dirname, "../review")
const idx = process.argv.indexOf("--note")
const note = idx === -1 ? "D01" : process.argv[idx+1]
if (!["D01", "D02", "D03", "D04", "D01-D04", "D05", "D06", "D07", "D08", "D09", "D10", "D11", "D12", "D13", "D14", "D15", "D16", "D17", "D18", "D19", "D20", "D21", "D22", "D23", "D24", "D25-orders", "D30-tests", "D33-tests", "D34-tests"].includes(note)) throw Error("Unknown review note")
const url = pathToFileURL(path.join(output, note+".html")).href

async function printNote() {
  const browser = await chromium.launch({
    headless:true, executablePath:process.argv[3] || undefined,
    args:["--enable-logging=stderr"]
  })
  try {
    const page = await browser.newPage({viewport:{width:651,height:880}})
    await page.route("**/*", route => route.request().url() === url ? route.continue() : route.abort())
    await page.emulateMedia({media:"print"})
    await page.goto(url)
    const check = await page.evaluate(async () => {
      await document.fonts.ready
      fit()
      const blocks = Array.from(document.querySelectorAll(".eq,p,h1,h2"))
      return {
        math: document.querySelectorAll(".katex").length,
        overflow: blocks.filter(b=>b.scrollWidth>b.clientWidth+2).map(b=>b.innerText.slice(0,60)),
        smallest: Math.min(...Array.from(document.querySelectorAll(".eq"), b=>parseInt(b.style.fontSize))),
        errors: document.querySelectorAll(".katex-error").length
      }
    })
    console.log(check)
    if(check.errors || check.overflow.length || check.math<100) throw Error("Reader layout check failed")
    if (process.argv.includes("--sample")) {
      await page.screenshot({path:path.join(output,"sample.png")})
    }
    const bookmarks = ["D04", "D01-D04", "D05", "D06", "D07", "D08", "D09", "D10", "D11", "D12", "D13", "D14", "D15", "D16", "D17", "D18", "D19", "D20", "D21", "D22", "D23", "D24", "D25-orders", "D30-tests", "D33-tests", "D34-tests"].includes(note)
    const pdf = await page.pdf({
      tagged:bookmarks, outline:bookmarks,
      preferCSSPageSize:true, displayHeaderFooter:true, headerTemplate:"<span></span>",
      footerTemplate:'<div style="width:100%;text-align:center;font-family:serif;font-size:10pt"><span class="pageNumber"></span></div>'
    })
    const pages = pdf.toString("latin1").match(/\/Type\s*\/Page\b/g)?.length
    if (!pages) throw Error("No PDF pages")
    fs.writeFileSync(path.join(output, note+".pdf"),pdf)
    console.log("PDF pages",pages)
  } finally {
    await browser.close()
  }
}
printNote().catch(e=>{console.error(e);process.exitCode=1})
