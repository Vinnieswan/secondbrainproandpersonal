from pathlib import Path
import csv
import os
os.environ.setdefault("MPLCONFIGDIR", "/tmp/servus-mpl")
os.environ.setdefault("XDG_CACHE_HOME", "/tmp/servus-cache")
import json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, MultipleLocator
from matplotlib.font_manager import FontProperties
from fontTools.ttLib import TTFont

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[3]
# Geist and Reducto Serif from existing repository brand assets.
font_sources = {
    'geist': ROOT / 'shared/sales-prospecting/apps/account-targeting/public/assets/geist-regular.woff2',
    'serif': ROOT / '.agents/skills/reducto-design/assets/brand/fonts/reducto-serif-regular.woff2',
}
fonts = {}
for name, source in font_sources.items():
    target = Path('/tmp') / f'servus-chart-{name}.ttf'
    font = TTFont(source)
    font.flavor = None
    font.save(target)
    fonts[name] = FontProperties(fname=str(target))
# Semantic palette follows the current neutral-first design guidance.
TOKENS = {'text-primary': '#1a1a19', 'text-secondary': '#6d6d68',
          'text-tertiary': '#a3a3a0', 'surface': '#ffffff',
          'surface-subtle': '#fafaf9', 'border-subtle': '#e5e5e3'}
ink, muted = TOKENS['text-primary'], TOKENS['text-secondary']
plt.rcParams.update({'svg.fonttype': 'path', 'pdf.fonttype': 42, 'axes.unicode_minus': False, 'text.parse_math': False})
fig = plt.figure(figsize=(16, 9), dpi=160, facecolor=TOKENS['surface'])
fig.text(.075, .925, 'Predictable cost as extraction scales',
         fontproperties=fonts['serif'], fontsize=32, color=ink)
fig.text(.075, .866, 'Annual total = $25,000 platform fee + $0.02 per page extracted',
         fontproperties=fonts['geist'], fontsize=16, color=muted)
ax = fig.add_axes([.105, .21, .78, .56])
ax.set_facecolor(TOKENS['surface'])
ax.set_xlim(0, 2_080_000)
ax.set_ylim(0, 75_000)
ax.set_axisbelow(True)
ax.yaxis.set_major_locator(MultipleLocator(25_000))
ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: '$0' if v == 0 else f'${v/1000:,.0f}k'))
ax.set_xticks([0, 500_000, 1_000_000, 1_500_000, 2_000_000])
ax.set_xticklabels(['0', '500k', '1M', '1.5M', '2M'])
ax.grid(axis='y', color=TOKENS['border-subtle'], linewidth=.65)
ax.tick_params(axis='both', colors=muted, length=0, pad=12, labelsize=13)
for label in ax.get_xticklabels() + ax.get_yticklabels():
    label.set_fontproperties(fonts['geist'])
    label.set_fontsize(13)
for side in ['top', 'right']:
    ax.spines[side].set_visible(False)
for side in ['left', 'bottom']:
    ax.spines[side].set_color(TOKENS['border-subtle'])
    ax.spines[side].set_linewidth(.7)
ax.set_xlabel('Total pages extracted in one year', fontproperties=fonts['geist'], fontsize=15, color=ink, labelpad=20)
ax.set_ylabel('Annual total cost (USD)', fontproperties=fonts['geist'], fontsize=15, color=ink, labelpad=24)
pages = [0, 2_000_000]
cost = [25_000, 65_000]
ax.fill_between(pages, 25_000, cost, color=TOKENS['surface-subtle'], zorder=1)
ax.hlines(25_000, 0, 2_000_000, color=TOKENS['text-tertiary'], linewidth=1.2, linestyles=(0, (5, 5)), zorder=2)
ax.plot(pages, cost, color=ink, linewidth=3.0, solid_capstyle='round', zorder=3)
ax.scatter([0], [25_000], color=ink, s=52, zorder=5, clip_on=False)
ax.text(90_000, 19_500, '$25,000 annual platform fee', fontproperties=fonts['geist'], fontsize=14, color=muted)
ax.scatter([390_000], [32_800], color=ink, s=42, zorder=5)
ax.annotate('390k pages · $32,800', xy=(390_000, 32_800), xytext=(240_000, 45_000),
            fontproperties=fonts['geist'], fontsize=14, color=ink,
            arrowprops={'arrowstyle': '-', 'color': TOKENS['text-tertiary'], 'lw': .9}, zorder=6)
ax.scatter([1_000_000], [45_000], color=ink, s=42, zorder=5)
ax.annotate('1M pages · $45,000', xy=(1_000_000, 45_000), xytext=(1_080_000, 39_000),
            fontproperties=fonts['geist'], fontsize=14, color=ink)
ax.scatter([2_000_000], [65_000], color=ink, s=42, zorder=5)
ax.text(1_975_000, 69_000, '2M pages · $65,000', ha='right', fontproperties=fonts['geist'], fontsize=14, color=ink)
fig.text(.075, .065, 'Illustrative annual pricing scenario. Additional services and taxes excluded.',
         fontproperties=fonts['geist'], fontsize=11, color=muted)
for extension in ['png', 'svg', 'pdf']:
    fig.savefig(OUT / f'servus-annual-cost-25000.{extension}', dpi=200, facecolor=fig.get_facecolor())
svg_file = OUT / 'servus-annual-cost-25000.svg'
svg_file.write_text('\n'.join(line.rstrip() for line in svg_file.read_text().splitlines()) + '\n')
plt.close(fig)
with (OUT / 'cost-data.csv').open('w') as stream:
    writer = csv.writer(stream, lineterminator='\n')
    writer.writerow(['annual_pages', 'platform_fee_usd', 'processing_cost_usd', 'total_cost_usd'])
    for n in [0, 90_000, 300_000, 390_000, 500_000, 1_000_000, 1_500_000, 2_000_000]:
        writer.writerow([n, 25_000, n*.02, 25_000+n*.02])
(OUT / 'assumptions.json').write_text(json.dumps({
    'platform_fee_usd_per_year': 25000, 'fee_source': 'User-requested illustrative scenario, November 24, 2026; not evidence of approval',
    'processing_rate_usd_per_page': .02, 'rate_source': 'Discussed seller rate on November 23; assumed for this visual',
    'period': 'One year; one platform fee', 'formula': '25000 + 0.02 * annual_pages',
    'comparison_cost': None, 'break_even': 'Cannot be calculated without a comparable alternative cost',
    '390000_page_example': 'Rough Treasury backfill plus full recurring year; planning scenario, not committed usage',
    'excluded': ['Separate services or endpoints', 'Taxes', 'Implementation or review labor'],
    'break_even_formula': '(25000 - alternative_fixed_cost) / (alternative_variable_cost_per_page - 0.02), when a nonnegative intersection exists'
}, indent=2)+'\n')
print(OUT / 'servus-annual-cost-25000.png')
