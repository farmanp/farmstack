const {chromium}=require('playwright')
const assert=require('node:assert/strict')
;(async()=>{
 const browser=await chromium.launch({channel:'chrome'})
 try{
 const p=await browser.newPage({viewport:{width:320,height:650}})
 await p.setContent(require('fs').readFileSync(__dirname+'/../skills/studio-maker/assets/studio-maker.html','utf8'))
 for(const [i,word] of ['prediction','sources','headline'].entries()){
 await p.locator('.viz-row button').nth(i).click()
 assert.ok((await p.locator('p').innerText()).includes(word))
 }
 await p.locator('[type=submit]').click()
 assert.match(await p.locator('[readonly]').inputValue(),/datasets/)
 await p.evaluate(()=>window.openai={sendFollowUpMessage:async m=>window.sent=m.prompt})
 await p.locator('textarea').first().fill('storyboarding')
 await p.locator('[type=submit]').click()
 assert.match(await p.evaluate(()=>window.sent),/storyboarding/)
 await p.locator('#maker-resume').click()
 assert.match(await p.evaluate(()=>window.sent),/resume/)
 console.log('Launcher interactions passed')
 }finally{await browser.close()}
})()
