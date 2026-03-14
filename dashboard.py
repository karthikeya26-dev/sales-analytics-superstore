import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import numpy as np
import warnings
warnings.filterwarnings('ignore')

# Load data
df = pd.read_csv('superstore_sales.csv', parse_dates=['Order Date'])
df['YearMonth'] = df['Order Date'].dt.to_period('M')
df['Quarter']   = df['Order Date'].dt.to_period('Q').astype(str)

# Colors
BLUE  = '#2563EB'
TEAL  = '#0D9488'
AMBER = '#D97706'
CORAL = '#DC4A2D'
GRAY  = '#6B7280'

plt.rcParams.update({
    'font.family': 'DejaVu Sans',
    'axes.spines.top': False,
    'axes.spines.right': False,
    'figure.facecolor': '#FAFAF8',
    'axes.facecolor': '#FAFAF8',
})

fig = plt.figure(figsize=(18, 20), facecolor='#FAFAF8')
gs  = gridspec.GridSpec(4, 3, figure=fig,
                        hspace=0.5, wspace=0.38,
                        top=0.93, bottom=0.05,
                        left=0.06, right=0.97)

fig.text(0.06, 0.96, 'Sales Performance Dashboard',
         fontsize=22, fontweight='bold', color='#1C1C1A')
fig.text(0.06, 0.945, 'Superstore 2021-2023  |  2,000 Transactions',
         fontsize=11, color=GRAY)

# Chart 1: Monthly Revenue Trend
ax1 = fig.add_subplot(gs[0, :])
monthly = df.groupby('YearMonth')['Sales'].sum().reset_index()
monthly['label'] = monthly['YearMonth'].astype(str)
x = range(len(monthly))
ax1.fill_between(x, monthly['Sales'], alpha=0.12, color=BLUE)
ax1.plot(x, monthly['Sales'], color=BLUE, linewidth=2.2,
         marker='o', markersize=4)
ax1.set_xticks(list(x)[::2])
ax1.set_xticklabels(monthly['label'].tolist()[::2],
                    rotation=35, ha='right', fontsize=8)
ax1.yaxis.set_major_formatter(
    plt.FuncFormatter(lambda v, _: f'${v/1e3:.0f}K'))
ax1.set_title('Monthly Revenue Trend', fontsize=12,
              fontweight='bold', loc='left', pad=8)
ax1.grid(axis='y', linestyle='--', alpha=0.35)

# Chart 2: Revenue by Category
ax2 = fig.add_subplot(gs[1, 0])
cat_data = df.groupby('Category')['Sales'].sum().sort_values()
ax2.barh(cat_data.index, cat_data.values,
         color=[CORAL, TEAL, BLUE], height=0.5)
for i, v in enumerate(cat_data.values):
    ax2.text(v + 500, i, f'${v/1e3:.0f}K',
             va='center', fontsize=8.5, color=GRAY)
ax2.set_title('Revenue by Category', fontsize=11,
              fontweight='bold', loc='left', pad=6)
ax2.xaxis.set_major_formatter(
    plt.FuncFormatter(lambda v, _: f'${v/1e3:.0f}K'))

# Chart 3: Sales by Region (Pie)
ax3 = fig.add_subplot(gs[1, 1])
reg = df.groupby('Region')['Sales'].sum().sort_values(ascending=False)
ax3.pie(reg, labels=reg.index, autopct='%1.1f%%',
        colors=[BLUE, TEAL, AMBER, CORAL],
        startangle=140,
        wedgeprops=dict(edgecolor='white', linewidth=1.5))
ax3.set_title('Sales by Region', fontsize=11,
              fontweight='bold', loc='left', pad=6)

# Chart 4: Profit Margin by Category
ax4 = fig.add_subplot(gs[1, 2])
cat_margin = df.groupby('Category').apply(
    lambda x: x['Profit'].sum() / x['Sales'].sum() * 100
)
bar_colors = [CORAL if v < 10 else TEAL for v in cat_margin]
ax4.bar(cat_margin.index, cat_margin.values,
        color=bar_colors, width=0.5)
for i, (cat, v) in enumerate(cat_margin.items()):
    ax4.text(i, v + 0.3, f'{v:.1f}%',
             ha='center', fontsize=9,
             fontweight='bold', color=GRAY)
ax4.set_title('Profit Margin by Category', fontsize=11,
              fontweight='bold', loc='left', pad=6)
ax4.set_ylabel('Margin (%)')

# Chart 5: Top 10 Sub-Categories
ax5 = fig.add_subplot(gs[2, :2])
top_sub = (df.groupby('Sub-Category')[['Sales', 'Profit']]
           .sum().sort_values('Sales', ascending=False).head(10))
x_pos = np.arange(len(top_sub))
w = 0.38
ax5.bar(x_pos - w/2, top_sub['Sales'],  w,
        label='Sales',  color=BLUE, alpha=0.85)
ax5.bar(x_pos + w/2, top_sub['Profit'], w,
        label='Profit', color=TEAL, alpha=0.85)
ax5.set_xticks(x_pos)
ax5.set_xticklabels(top_sub.index, rotation=30,
                    ha='right', fontsize=8.5)
ax5.set_title('Top 10 Sub-Categories - Sales vs Profit',
              fontsize=11, fontweight='bold', loc='left', pad=6)
ax5.yaxis.set_major_formatter(
    plt.FuncFormatter(lambda v, _: f'${v/1e3:.0f}K'))
ax5.legend(fontsize=9, framealpha=0)
ax5.grid(axis='y', linestyle='--', alpha=0.3)

# Chart 6: Sales by Segment (Donut)
ax6 = fig.add_subplot(gs[2, 2])
seg_data = df.groupby('Segment')['Sales'].sum()
ax6.pie(seg_data, labels=seg_data.index, autopct='%1.1f%%',
        colors=[BLUE, AMBER, CORAL],
        startangle=90,
        wedgeprops=dict(width=0.55,
                        edgecolor='white', linewidth=1.5))
ax6.set_title('Sales by Segment', fontsize=11,
              fontweight='bold', loc='left', pad=6)

# Chart 7: Quarterly Revenue by Category
ax7 = fig.add_subplot(gs[3, :])
qtr = (df.groupby(['Quarter', 'Category'])['Sales']
       .sum().unstack().fillna(0))
x_q = np.arange(len(qtr))
w2  = 0.26
ax7.bar(x_q - w2, qtr.get('Technology', 0),      w2,
        label='Technology',      color=BLUE,  alpha=0.85)
ax7.bar(x_q,      qtr.get('Furniture', 0),        w2,
        label='Furniture',       color=TEAL,  alpha=0.85)
ax7.bar(x_q + w2, qtr.get('Office Supplies', 0),  w2,
        label='Office Supplies', color=AMBER, alpha=0.85)
ax7.set_xticks(x_q)
ax7.set_xticklabels(qtr.index.tolist(), fontsize=8.5)
ax7.set_title('Quarterly Revenue by Category', fontsize=11,
              fontweight='bold', loc='left', pad=6)
ax7.yaxis.set_major_formatter(
    plt.FuncFormatter(lambda v, _: f'${v/1e3:.0f}K'))
ax7.legend(fontsize=9, framealpha=0, ncol=3)
ax7.grid(axis='y', linestyle='--', alpha=0.3)

# Save
plt.savefig('sales_dashboard.png', dpi=150,
            bbox_inches='tight', facecolor='#FAFAF8')
plt.close()
print("Dashboard saved as sales_dashboard.png")