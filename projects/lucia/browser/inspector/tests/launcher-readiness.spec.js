import {test,expect} from "@playwright/test";
import {readFile} from "node:fs/promises";

test("embedded comparison recovers from startup failure and an empty profile",async({page,baseURL})=>{
 await page.setViewportSize({width:390,height:844});
 const parent=new URL("/readiness-test",baseURL);
 await page.route(parent.href,route=>route.fulfill({
  contentType:"text/html",
  body:`<script>
   window.states=[];
   addEventListener("message",event=>{
    if(event.origin===location.origin&&event.source===document.querySelector("iframe").contentWindow&&
       event.data?.type==="portfolio.workbench.status.v1"&&event.data.project==="LUCIA"){
     window.states.push(event.data.state);
    }
   });
  </script><iframe title="LUCIA" src="${new URL(baseURL).pathname}"></iframe>`
 }));
 const wasm="**/*.wasm";
 await page.route(wasm,route=>route.fulfill({status:503,body:"unavailable"}));
 const profileURL=new URL("example-profile.json",baseURL).href;
 let emptyProfiles=0;
 await page.route(profileURL,route=>{
  emptyProfiles++;
  return route.fulfill({status:200,body:""});
 });
 await page.goto(parent.href);
 const frame=page.frameLocator("iframe");
 const states=()=>page.evaluate(()=>window.states);
 await expect.poll(states).toEqual(["error"]);
 await page.unroute(wasm);
 await frame.locator("#restart").press("Enter");
 await expect.poll(states).toEqual(["error","ready"]);
 await expect(frame.locator("#report")).toBeDisabled();
 const profile=frame.locator("#profile");
 await expect(profile).toHaveValue(/synthetic-profile/);
 expect(emptyProfiles).toBe(1);
 const fixture=await readFile(new URL("../web/example-profile.json",import.meta.url),"utf8");
 const input=await profile.inputValue();
 expect(input).toBe(fixture);
 const compare=frame.locator("#compare");
 const download=async()=>{
  const pending=page.waitForEvent("download");
  await frame.locator("#report").press("Enter");
  return readFile(await(await pending).path(),"utf8");
 };
 await compare.press("Enter");
 await expect(frame.locator("#decision")).toContainText("comparison: pass");
 const report=await download();
 await profile.fill("{");
 await expect(frame.locator("#report")).toBeDisabled();
 await compare.press("Enter");
 await expect(frame.locator("#status")).toContainText("invalid_profile_json");
 await expect(frame.locator("#report")).toBeDisabled();
 await profile.fill(input);
 await compare.press("Enter");
 await expect(frame.locator("#report")).toBeEnabled();
 expect(await download()).toBe(report);
 expect(await states()).toEqual(["error","ready"]);
});
