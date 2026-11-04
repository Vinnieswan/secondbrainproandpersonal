import { test, expect } from '@playwright/test';
import type { Page } from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';

async function signIn(page: Page, path='/') {
  await page.goto(path);
  await page.getByLabel('Workspace password').fill('browser-tests-only-do-not-deploy');
  await page.getByRole('button',{name:'Open workspace',exact:true}).click();
  await expect(page.getByRole('heading',{name:'Know who. Know why.'})).toBeVisible();
}

test('executive business cases preserve evidence, economics, filters and keyboard navigation',async({page,context})=>{
  await context.grantPermissions(['clipboard-read','clipboard-write']);
  await signIn(page);
  const panel=page.getByRole('region',{name:'Profitable growth, grounded in the workflow'});
  await expect(panel).toBeVisible();
  await expect(panel.getByRole('table',{name:'Executive priorities and KPIs'})).toContainText('Divisional CEO');
  for(const [organization,count] of [['Global Forwarding',4],['GPAM',2],['Customs',1]] as const) {
    await page.getByRole('tab',{name:organization,exact:true}).click();
    await expect(page.getByRole('tab',{name:organization,exact:true})).toHaveAttribute('aria-selected','true');
    await expect(panel.locator('.account-hypotheses article')).toHaveCount(count);
    if(organization!=='Global Forwarding') await expect(panel.locator('.persona-problems article')).toHaveCount(3);
    await panel.getByText('Business case, value model and validation',{exact:true}).first().click();
    await expect(panel.getByText('Disconfirm / stop:',{exact:true}).first()).toBeVisible();
    await expect(panel.getByText('Value model',{exact:true}).first()).toBeVisible();
  }
  await page.getByRole('tab',{name:'Customs',exact:true}).focus();
  await page.keyboard.press('Home');
  await expect(page.getByRole('tab',{name:'Global Forwarding',exact:true})).toBeFocused();
  await page.keyboard.press('ArrowRight');
  await expect(page.getByRole('tab',{name:'GPAM',exact:true})).toBeFocused();
  await panel.getByRole('button',{name:'Copy this brief'}).click();
  const copied=await page.evaluate(()=>navigator.clipboard.readText());
  expect(copied).toContain('Role-to-KPI table');
  expect(copied).toContain('Disconfirm / stop');
  expect(copied).toContain('Make the second country cheaper');
  expect(copied).toContain('https://docs.reducto.ai');
  await panel.getByRole('button',{name:'Find people for this conversation'}).click();
  await expect(page.getByLabel('Organization',{exact:true})).toHaveValue('gpam');
  await expect(page.getByText('8 people',{exact:true})).toBeVisible();
  await page.setViewportSize({width:390,height:844});
  for(const organization of ['Global Forwarding','GPAM','Customs']) {
    await page.getByRole('tab',{name:organization,exact:true}).click();
    await panel.getByText('Business case, value model and validation',{exact:true}).first().click();
    expect(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth)).toBe(true);
  }
  const accessibility=await new AxeBuilder({page}).withTags(['wcag2a','wcag2aa','wcag21aa']).analyze();
  expect(accessibility.violations).toEqual([]);
});

test('all contacts are searchable; GPAM membership and employer warnings remain clear',async({page})=>{
  const errors:string[]=[];page.on('pageerror',error=>errors.push(error.message));
  expect((await page.request.get('/api/snapshot')).status()).toBe(401);
  await signIn(page);
  await expect(page.getByText('123 people',{exact:true})).toBeVisible();
  await page.getByLabel('Organization',{exact:true}).selectOption('gpam');
  await expect(page.getByText('8 people',{exact:true})).toBeVisible();
  await page.getByRole('button',{name:'Open Ardian Halili',exact:true}).click();
  await expect(page.getByLabel('Person snapshot')).toContainText('GPAM membership is inferred');
  await page.getByRole('button',{name:'Reset filters'}).click();
  await page.getByLabel('Search contacts').fill('Bertolino');
  await page.getByRole('button',{name:'Open Alexandre Bertolino',exact:true}).click();
  await expect(page.getByLabel('Person snapshot')).toContainText('Keep out of the DHL call list');
  await expect(page.getByRole('button',{name:'Add to call list',exact:true})).toBeDisabled();
  await page.getByLabel('Search contacts').fill('schuler');
  await expect(page.getByRole('button',{name:'Open Frank Schüler',exact:true})).toBeVisible();
  expect(errors).toEqual([]);
});

test('call plans persist, links reopen the correct person, and a second device sees saved notes',async({page,browser})=>{
  await signIn(page);
  await page.getByLabel('Search contacts').fill('Tim Robertson');
  await page.getByRole('button',{name:'Open Tim Robertson',exact:true}).click();
  await page.getByLabel('Call notes',{exact:true}).fill('Confirm the customs sponsor and the first country.');
  await page.getByLabel('Call status',{exact:true}).selectOption('follow_up');
  await page.getByLabel('Follow-up date',{exact:true}).fill('2026-11-06');
  await page.getByRole('button',{name:'Add to call list',exact:true}).click();
  await expect(page.getByRole('status')).toContainText('Saved. Available on your other devices.');
  const link=page.url();expect(link).toContain('contact=dhl%3Atim-robertson');
  await page.reload();
  await expect(page.getByLabel('Call notes',{exact:true})).toHaveValue('Confirm the customs sponsor and the first country.');
  const other=await browser.newContext({viewport:{width:390,height:844}});
  const phone=await other.newPage();
  await signIn(phone,link);
  await phone.getByRole('button',{name:'Open Tim Robertson',exact:true}).click();
  await expect(phone.getByRole('dialog',{name:'Person snapshot'})).toBeVisible();
  await expect(phone.getByLabel('Call notes',{exact:true})).toHaveValue('Confirm the customs sponsor and the first country.');
  await expect(phone.getByLabel('Follow-up date',{exact:true})).toHaveValue('2026-11-06');
  await other.close();
  await page.getByRole('button',{name:/My call list/}).click();
  await expect(page.getByRole('button',{name:'Open Tim Robertson',exact:true})).toBeVisible();
});

test('structure uses sourced concepts and displays the original protected diagram',async({page})=>{
  await signIn(page);
  await page.getByRole('button',{name:'DHL structure',exact:true}).click();
  await expect(page.getByRole('heading',{name:'One account. Different doors.'})).toBeVisible();
  await expect(page.getByRole('heading',{name:'Connect three roles'})).toBeVisible();
  await expect(page.getByText('Adviser-described relationships, not a verified reporting chart.',{exact:false})).toBeVisible();
  await page.getByRole('img',{name:/Emon's sketch places GPAM/}).scrollIntoViewIfNeeded();
  await expect(page.getByRole('img',{name:/Emon's sketch places GPAM/})).toBeVisible();
  expect(await page.getByRole('img',{name:/Emon's sketch places GPAM/}).evaluate((img:HTMLImageElement)=>img.complete&&img.naturalWidth>0)).toBe(true);
  await page.getByRole('button',{name:'Maja Smidt',exact:true}).click();
  await expect(page.getByLabel('Person snapshot')).toContainText('Maja Smidt');
});

test('desktop and mobile remain accessible and fit the screen',async({page})=>{
  await signIn(page);
  const saved=await (await page.request.get('/api/activity')).json();
  for (const [id,value] of Object.entries(saved)) {
    await page.request.put('/api/activity/'+encodeURIComponent(id),{headers:{Origin:'http://127.0.0.1:4173'},data:{...(value as object),status:'not_started',pinned:false,notes:'',nextCall:''}});
  }
  await page.reload();
  await expect(page.getByRole('heading',{name:'Know who. Know why.'})).toBeVisible();
  await page.screenshot({path:'test-results/desktop.png',fullPage:true});
  const desktop=await new AxeBuilder({page}).withTags(['wcag2a','wcag2aa','wcag21aa']).analyze();
  expect(desktop.violations).toEqual([]);
  await page.getByRole('button',{name:'DHL structure',exact:true}).click();
  await expect(page.getByRole('heading',{name:'Connect three roles'})).toBeVisible();
  const structure=await new AxeBuilder({page}).withTags(['wcag2a','wcag2aa','wcag21aa']).analyze();
  expect(structure.violations).toEqual([]);
  await page.screenshot({path:'test-results/structure.png',fullPage:true});
  await page.getByRole('button',{name:'People 123',exact:true}).click();
  await page.setViewportSize({width:390,height:844});
  await expect(page.getByRole('heading',{name:'Know who. Know why.'})).toBeVisible();
  expect(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth)).toBe(true);
  await page.getByRole('button',{name:'Open Emtiaz Ahamed Emon',exact:true}).click();
  await expect(page.getByRole('dialog',{name:'Person snapshot'})).toBeVisible();
  const mobile=await new AxeBuilder({page}).withTags(['wcag2a','wcag2aa','wcag21aa']).analyze();
  expect(mobile.violations).toEqual([]);
  await page.screenshot({path:'test-results/mobile-person.png'});
  await page.keyboard.press('Escape');
  await expect(page.getByRole('dialog',{name:'Person snapshot'})).not.toBeVisible();
  await page.evaluate(()=>window.scrollTo({top:0}));
  await page.screenshot({path:'test-results/mobile.png'});
});
