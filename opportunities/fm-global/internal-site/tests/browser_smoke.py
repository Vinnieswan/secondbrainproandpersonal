#!/usr/bin/env python3
"""Optional interactive verification. Install Playwright and a Chromium browser first.

Run local site, then: python3 tests/browser_smoke.py --base-url http://127.0.0.1:8080/
Override browser executable with PLAYWRIGHT_CHROMIUM_EXECUTABLE when needed.
This script reads site data and opens local UI only; it does not send messages or change sources.
"""
import json, re, pathlib, urllib.parse, os, argparse
from playwright.sync_api import sync_playwright, expect

ROOT = pathlib.Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description='Browser smoke tests for a running FM static workspace.')
parser.add_argument('--base-url', default='http://127.0.0.1:8080/')
parser.add_argument('--output-dir', default='/tmp/fm-workspace-browser-check')
options = parser.parse_args()
OUT = pathlib.Path(options.output_dir)
OUT.mkdir(parents=True, exist_ok=True)
BASE = options.base_url.rstrip('/') + '/'
CONFIG = {'executablePath': os.getenv('PLAYWRIGHT_CHROMIUM_EXECUTABLE'), 'args': json.loads(os.getenv('PLAYWRIGHT_CHROMIUM_ARGS', '[]'))}
TOTAL = len(json.loads((ROOT / 'public/data/stakeholders.json').read_text()))
WORKFLOWS = len(json.loads((ROOT / 'public/data/account.json').read_text())['workflows'])
report = {'checks': [], 'pageErrors': [], 'externalRequests': [], 'failedResponses': [], 'screenshots': [], 'issues': []}

def record(name, **details):
    report['checks'].append({'name':name, 'passed': True, **details})

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=CONFIG['executablePath'], args=CONFIG['args'], headless=True)
    context = browser.new_context(viewport={'width':1440,'height':1100}, accept_downloads=True)
    page = context.new_page()
    page.on('pageerror', lambda error: report['pageErrors'].append(str(error)))
    page.on('request', lambda request: report['externalRequests'].append(request.url) if request.url.startswith(('http:','https:')) and urllib.parse.urlsplit(request.url).netloc != urllib.parse.urlsplit(BASE).netloc else None)
    page.on('response', lambda response: report['failedResponses'].append({'url':response.url,'status':response.status}) if response.status>=400 else None)
    page.goto(BASE, wait_until='networkidle')
    expect(page.locator('h1')).to_have_text('FM account workspace')
    record('Initial data load and overview render')
    expect(page.locator('#capacity-value')).to_have_text('$50,000')
    expect(page.locator('#efficiency-value')).to_have_text('5% labor-efficiency improvement')
    expect(page.locator('main')).to_contain_text('These are assumptions, not FM volumes, budgets, savings or margin targets.')
    page.locator('#prep-share').fill('50'); page.locator('#effort-reduction').fill('40'); page.locator('#eligible-cost').fill('2000000')
    expect(page.locator('#capacity-value')).to_have_text('$400,000')
    expect(page.locator('#efficiency-value')).to_have_text('20% labor-efficiency improvement')
    record('Financial scenario defaults, arithmetic and assumptions disclaimer')
    page.locator('#prep-share').fill('25'); page.locator('#effort-reduction').fill('20'); page.locator('#eligible-cost').fill('1000000')
    page.screenshot(path=str(OUT/'overview-desktop.png'), full_page=True); report['screenshots'].append('overview-desktop.png')

    for view, expected in [('workflows','Workflow hypotheses'),('stakeholders','Stakeholder map'),('engagement','Engagement plan'),('evidence','Evidence library'),('transcript','Podcast & conversation history'),('overview','FM account workspace')]:
        page.locator(f'#navigation [data-view="{view}"]').click()
        expect(page.locator('h1')).to_have_text(expected)
        expect(page.locator(f'#navigation [data-view="{view}"]')).to_have_attribute('aria-current','page')
    record('All six navigation views and active indicators')

    page.locator('[data-view="workflows"]').click()
    expect(page.locator('h1')).to_have_text('Workflow hypotheses')
    workflow_buttons=page.locator('[data-workflow]')
    workflows=workflow_buttons.count()
    assert workflows==WORKFLOWS,workflows
    for idx in range(workflows):
        workflow_buttons.nth(idx).click();expect(page.locator('#detail-dialog')).to_be_visible()
        for expected in ['Business problem and evidence','Human review','Alternatives and objections','Reasons to reject the hypothesis','Discovery questions']:
            expect(page.locator('#dialog-body')).to_contain_text(expected)
        page.keyboard.press('Escape');expect(page.locator('#detail-dialog')).not_to_be_visible()
    record('Workflow detail dialogs and Escape behavior', workflows=workflows)

    page.locator('[data-view="stakeholders"]').click()
    expect(page.locator('#contact-count')).to_have_text(f'{TOTAL} of {TOTAL} contacts')
    page.locator('#contact-search').fill('Jeevan')
    expect(page.locator('#contact-count')).to_have_text(f'1 of {TOTAL} contacts')
    page.get_by_role('button',name='Jeevan Pendli',exact=True).click()
    expect(page.locator('#detail-dialog')).to_be_visible()
    expect(page.locator('#dialog-body')).to_contain_text('Gift candidate: Yes')
    expect(page.locator('#dialog-body')).to_contain_text('Not verified')
    expect(page.locator('#dialog-title')).to_have_text('Jeevan Pendli')
    page.screenshot(path=str(OUT/'jeevan-dialog.png'),full_page=True);report['screenshots'].append('jeevan-dialog.png')
    page.locator('#close-dialog').click();expect(page.get_by_role('button',name='Jeevan Pendli',exact=True)).to_be_focused()
    page.locator('#contact-search').fill('')
    page.locator('#contact-gift').select_option('nominated')
    expect(page.locator('#contact-count')).to_have_text(f'1 of {TOTAL} contacts')
    page.locator('#contact-gift').select_option('')
    page.locator('#contact-unit').select_option('Global Claims')
    expect(page.locator('#contact-count')).to_have_text(f'1 of {TOTAL} contacts')
    page.locator('#contact-unit').select_option('')
    page.locator('#contact-search').fill('zz-no-person')
    expect(page.locator('.empty-state')).to_contain_text('No contacts match')
    page.locator('#contact-search').fill('')
    record('Contact search, function/gift filters, no-result state, Jeevan qualifications and dialog focus restoration')

    page.locator('[data-view="engagement"]').click()
    page.locator('details').first.locator('summary').click()
    assert page.locator('details').first.get_attribute('open') is not None
    expect(page.locator('main')).to_contain_text('Recent AI initiatives')
    record('Engagement plan, expandable questions and AI timeline')

    page.locator('[data-view="evidence"]').click()
    expect(page.locator('#source-results article').first).to_be_visible()
    all_sources=page.locator('#source-results article').count()
    page.locator('#source-search').fill('claims')
    filtered=page.locator('#source-results article').count()
    assert 0 < filtered < all_sources
    page.locator('#source-search').fill('zz-no-source')
    expect(page.locator('#source-results')).to_contain_text('No sources match')
    page.locator('#source-search').fill('')
    types=page.locator('#source-type option').all_text_contents()
    page.locator('#source-type').select_option(index=1)
    assert page.locator('#source-results article').count()>0
    page.locator('#source-type').select_option('')
    record('Source search and source-type filtering',sources=all_sources,claims_matches=filtered)
    documents=json.loads((ROOT/'public/data/documents.json').read_text())
    for document in documents:
        response=context.request.get(BASE+document['path'])
        assert response.status==200,(document['path'],response.status)
    record('All downloadable document files return 200',documents=len(documents))

    page.locator('[data-view="transcript"]').click()
    expect(page.locator('#podcast-text')).to_contain_text('Welcome to Sound Policy from FM.')
    page.locator('#transcript-search').fill('engineering')
    matches=page.locator('#podcast-text mark').count();assert matches>1
    first=page.locator('mark[data-current="true"]').get_attribute('id')
    page.get_by_role('button',name='Next match',exact=True).click()
    assert page.locator('mark[data-current="true"]').get_attribute('id')!=first
    page.get_by_role('button',name='Previous match',exact=True).click()
    assert page.locator('mark[data-current="true"]').get_attribute('id')==first
    page.locator('#transcript-search').fill('zz-no-phrase')
    expect(page.locator('#transcript-match-count')).to_have_text('0 matches')
    page.locator('#transcript-search').fill('')
    podcast=next(d for d in documents if re.search(r'podcast.*\.txt$|transcript.*\.txt$',d['path'],re.I))
    with page.expect_download() as dl:
        page.locator(f'a[href="./{podcast["path"]}"][download]').click()
    downloaded=pathlib.Path(dl.value.path()).read_bytes()
    assert downloaded==(ROOT/'public'/podcast['path']).read_bytes()
    page.screenshot(path=str(OUT/'transcript-desktop.png'),full_page=True);report['screenshots'].append('transcript-desktop.png')
    record('Full transcript search/next/previous/empty search and byte-identical file download',engineering_matches=matches)

    page.goto(BASE,wait_until='networkidle');page.keyboard.press('Tab')
    expect(page.locator('.skip-link')).to_be_focused()
    page.keyboard.press('Enter');expect(page.locator('main')).to_be_focused()
    record('Keyboard skip link focuses main content')
    page.set_viewport_size({'width':390,'height':844})
    widths=[]
    for view in ['overview','workflows','stakeholders','engagement','evidence','transcript']:
        page.locator(f'[data-view="{view}"]').click()
        page.wait_for_timeout(120)
        metric=page.evaluate('({scroll:document.documentElement.scrollWidth,client:document.documentElement.clientWidth})')
        widths.append({'view':view,**metric})
        assert metric['scroll']<=metric['client']+1,(view,metric)
    page.locator('[data-view="overview"]').click()
    expect(page.locator('h1')).to_have_text('FM account workspace')
    page.wait_for_timeout(200)
    page.screenshot(path=str(OUT/'overview-mobile.png'),full_page=True);report['screenshots'].append('overview-mobile.png')
    record('All six mobile views fit viewport; intentional table/nav scroll stays contained',widths=widths)
    assert not report['pageErrors'],report['pageErrors']
    assert not report['externalRequests'],report['externalRequests']
    assert not report['failedResponses'],report['failedResponses']
    record('No runtime JS errors, failed responses or unsolicited external network requests')
    browser.close()

(OUT/'report.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
