# pages/discounts.py — Diagnose: "How do discounts affect profit?"
import streamlit as st
from utils import load_data, kpis

df = load_data()
period = f"{df['order_year'].min()}–{df['order_year'].max()}"

st.title('How do discounts affect profit?')
st.caption(f'All Superstore orders, {period}.')

discounted = df[df['discount'] > 0]
full_price = df[df['discount'] <= 0]

# 1. share of sales sold at a discount
discount_sales_share = discounted['sales'].sum() / df['sales'].sum()

# 2. margin on discounted lines, gap to full-price lines as delta
disc_margin = kpis(discounted)['margin']
full_margin = kpis(full_price)['margin']
margin_gap = disc_margin - full_margin

# 3. number of loss-making order lines
loss_lines = int((df['profit'] < 0).sum())

c1, c2, c3 = st.columns(3)

c1.metric(
    'Share of sales sold at a discount',
    f'{discount_sales_share:.1%}',
    border=True,
    height='stretch',
)

c2.metric(
    'Margin on discounted lines',
    f'{disc_margin:.1%}',
    f'{margin_gap * 100:+.1f} pts vs full price',
    delta_color='blue' if margin_gap >= 0 else 'orange',
    border=True,
    height='stretch',
)

c3.metric(
    'Loss-making order lines',
    f'{loss_lines:,}',
    border=True,
    height='stretch',
)