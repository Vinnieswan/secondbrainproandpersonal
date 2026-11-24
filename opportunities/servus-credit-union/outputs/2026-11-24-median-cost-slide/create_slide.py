from pathlib import Path
import os, csv, json
os.environ.setdefault('MPLCONFIGDIR', '/tmp/servus-mpl')
os.environ.setdefault('XDG_CACHE_HOME', '/tmp/servus-cache')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
from matplotlib.patches import FancyBboxPatch
from fontTools.ttLib import TTFont
from statistics import median
OUT=Path(__file__).resolve().parent
ROOT=OUT.parents[3]
fonts={}
for key,source in [('geist',ROOT/'shared/sales-prospecting/apps/account-targeting/public/assets/geist-regular.woff2'),('serif',ROOT/'.agents/skills/reducto-design/assets/brand/fonts/reducto-serif-regular.woff2')]:
    target=Path('/tmp')/f'servus-chart-{key}.ttf'
    if not target.exists():
        f=TTFont(source); f.flavor=None; f.save(target)
    fonts[key]=FontProperties(fname=str(target))
rows=[(5,.50),(8,.41),(36,.48),(7,.36),(31,.46),(9,.64),(89,.46),(7,.47)]
med=median([c/p for p,c in rows]); rate=.02
reduction=1-rate/med
TOKENS={'text-primary':'#1a1a19','text-secondary':'#6d6d68','text-tertiary':'#a3a3a0','surface':'#ffffff','surface-subtle':'#fafaf9','border-subtle':'#e5e5e3'}
ink=TOKENS['text-primary']; muted=TOKENS['text-secondary']
plt.rcParams.update({'text.parse_math':False,'svg.fonttype':'path','pdf.fonttype':42})
fig=plt.figure(figsize=(16,9),dpi=200,facecolor=TOKENS['surface'])
fig.text(.07,.90,'Processing cost per page',fontproperties=fonts['serif'],fontsize=34,color=ink)
fig.text(.07,.835,'Azure sample median compared with Reducto’s quoted rate',fontproperties=fonts['geist'],fontsize=17,color=muted)
ax=fig.add_axes([.07,.27,.56,.43])
ax.barh([1,0],[med*100,rate*100],height=.20,color=[TOKENS['text-tertiary'],ink])
ax.set_xlim(0,6.2); ax.set_ylim(-.55,1.55)
ax.set_xticks([0,1,2,3,4,5,6]);ax.set_xticklabels([f'{x}¢' for x in range(7)])
ax.set_yticks([])
ax.tick_params(axis='x',length=0,pad=12,colors=muted)
for t in ax.get_xticklabels():t.set_fontproperties(fonts['geist']);t.set_fontsize(12)
for side in ax.spines:ax.spines[side].set_visible(False)
ax.set_axisbelow(True);ax.grid(axis='x',color=TOKENS['border-subtle'],linewidth=.5)
ax.text(0,1.28,'Azure internal solution · sample median',fontproperties=fonts['geist'],fontsize=15,color=ink)
ax.text(0,.28,'Reducto · quoted processing rate',fontproperties=fonts['geist'],fontsize=15,color=ink)
ax.text(med*100+.12,1,'5.13¢',va='center',fontproperties=fonts['geist'],fontsize=23,color=ink)
ax.text(rate*100+.12,0,'2.00¢',va='center',fontproperties=fonts['geist'],fontsize=23,color=ink)
ax.set_xlabel('USD cents per page',fontproperties=fonts['geist'],fontsize=13,color=muted,labelpad=18)
fig.add_artist(FancyBboxPatch((.70,.35),.235,.31,boxstyle='round,pad=0.016,rounding_size=0.012',transform=fig.transFigure,facecolor=TOKENS['surface-subtle'],edgecolor=TOKENS['border-subtle'],linewidth=.5))
fig.text(.722,.52,'61%',fontproperties=fonts['serif'],fontsize=66,color=ink)
fig.text(.724,.435,'below the Azure\nsample median',fontproperties=fonts['geist'],fontsize=18,color=ink,linespacing=1.4)
fig.text(.07,.13,'Basis: median of document-level cost/page across 8 financial statements. Overall sample cost: 1.97¢/page.',fontproperties=fonts['geist'],fontsize=11,color=muted)
fig.text(.07,.085,'Processing only. Reducto’s annual platform fee and additional charges are excluded. Figures use rounded screenshot values.',fontproperties=fonts['geist'],fontsize=11,color=muted)
for ext in ['png','svg','pdf']:fig.savefig(OUT/f'median-cost-comparison.{ext}',dpi=200,facecolor=fig.get_facecolor())
svg=OUT/'median-cost-comparison.svg';svg.write_text('\n'.join(x.rstrip() for x in svg.read_text().splitlines())+'\n')
plt.close(fig)
(OUT/'calculations.json').write_text(json.dumps({'source':'Two FS Extraction Evaluation screenshots supplied by user, November 24, 2026. Column M total USD/document; column O pages. Displayed costs rounded to cents. Model label is source wording, not independently verified.','rows':[{'pages':p,'azure_cost_usd':c,'cost_per_page_usd':c/p}for p,c in rows],'median_cost_per_page_usd':med,'reducto_rate_per_page_usd':rate,'difference_vs_median_fraction':reduction,'aggregate_sample_cost_usd':3.78,'total_pages':192,'weighted_cost_per_page_usd':3.78/192,'excluded':'Reducto annual platform fee, additional charges, and internal implementation/maintenance costs','claim':'61% below the sample median; not a 61% reduction in total sample or annual spend'},indent=2)+'\n')
print(f'Median {med:.8f}; reduction {reduction:.4%}; exported PNG, SVG, PDF')
