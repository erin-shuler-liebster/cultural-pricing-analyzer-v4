import io
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from price_audit import fetch_text, quick_tags
from cultural_model import dimension_scores, align_to_market, TARGET, narrative

st.set_page_config(page_title='Cultural Pricing Audit', layout='wide')
st.title('🌍 Cultural Pricing Communication Audit — Chapter 4 Alignment')
st.caption('Audits price communication vs Hofstede-aligned preferences for FI, FR, DE, ES, US (from Chapter 4).')

markets = ['Finland','France','Germany','Spain','United States']
dimensions = ['PDI','IDV','UAI','MAS','LTO','IVR']

tab1, tab2 = st.tabs(['Single URL audit', 'Two-site comparison'])

with tab1:
    url = st.text_input('Enter a product/pricing URL')
    cols = st.multiselect('Select markets to audit', markets, default=markets)
    run = st.button('Run audit', disabled=not url, type='primary')
    if run:
        try:
            text = fetch_text(url)
            tags = quick_tags(text)
            scores = dimension_scores(text)
            rows = []
            for m in cols:
                overall, gaps = align_to_market(scores, m)
                rows.append({
                    'Market': m,
                    'OverallAlignment': round(overall, 3),
                    'PDI': round(scores['PDI'], 3),
                    'IDV': round(scores['IDV'], 3),
                    'UAI': round(scores['UAI'], 3),
                    'MAS': round(scores['MAS'], 3),
                    'LTO': round(scores['LTO'], 3),
                    'IVR': round(scores['IVR'], 3),
                })
            df = pd.DataFrame(rows).sort_values('OverallAlignment', ascending=False)
            st.subheader('Results table')
            st.dataframe(df, use_container_width=True)

            dim_df = pd.melt(
                df, id_vars=['Market','OverallAlignment'],
                value_vars=['PDI','IDV','UAI','MAS','LTO','IVR'],
                var_name='Dimension', value_name='Score'
            )
            fig = px.line(dim_df, x='Dimension', y='Score', color='Market', markers=True, range_y=[0,1])
            fig.update_layout(margin=dict(l=10,r=10,t=10,b=10))
            st.plotly_chart(fig, use_container_width=True)
            try:
                png = fig.to_image(format='png')
                st.download_button('⬇ Download dimensions chart (PNG)', data=png, file_name='single_audit_dimensions.png', mime='image/png')
            except Exception:
                st.info('PNG export requires kaleido (already in requirements).')

            st.subheader('Signals detected (quick tags)')
            st.json(tags)

            st.subheader('Market notes (Chapter-4 alignment)')
            for m in df['Market']:
                st.markdown(f'**{m}** — ' + narrative(scores, m))

            st.download_button('⬇ Download scores (CSV)', data=df.to_csv(index=False).encode('utf-8'), file_name='audit_single.csv', mime='text/csv')

        except Exception as e:
            st.error(f'Audit failed: {e}')

with tab2:
    c1, c2 = st.columns(2)
    with c1:
        url_a = st.text_input('URL A')
    with c2:
        url_b = st.text_input('URL B')
    cols2 = st.multiselect('Select markets to compare', markets, default=markets)
    compare = st.button('Compare A vs B', disabled=not (url_a and url_b))
    if compare:
        try:
            ta = fetch_text(url_a); tb = fetch_text(url_b)
            sa = dimension_scores(ta); sb = dimension_scores(tb)
            rows = []
            for m in cols2:
                oa, _ = align_to_market(sa, m)
                ob, _ = align_to_market(sb, m)
                rows.append({'Market': m, 'URL': 'A', 'OverallAlignment': round(oa,3),
                             'PDI':round(sa['PDI'],3),'IDV':round(sa['IDV'],3),'UAI':round(sa['UAI'],3),
                             'MAS':round(sa['MAS'],3),'LTO':round(sa['LTO'],3),'IVR':round(sa['IVR'],3)})
                rows.append({'Market': m, 'URL': 'B', 'OverallAlignment': round(ob,3),
                             'PDI':round(sb['PDI'],3),'IDV':round(sb['IDV'],3),'UAI':round(sb['UAI'],3),
                             'MAS':round(sb['MAS'],3),'LTO':round(sb['LTO'],3),'IVR':round(sb['IVR'],3)})
            dfc = pd.DataFrame(rows)
            st.subheader('Side-by-side results by market')
            st.dataframe(dfc, use_container_width=True)

            figb = px.bar(dfc, x='Market', y='OverallAlignment', color='URL', barmode='group', range_y=[0,1])
            figb.update_layout(margin=dict(l=10,r=10,t=10,b=10))
            st.plotly_chart(figb, use_container_width=True)
            try:
                pnga = figb.to_image(format='png')
                st.download_button('⬇ Download alignment bars (PNG)', data=pnga, file_name='comparison_overall.png', mime='image/png')
            except Exception:
                st.info('PNG export needs kaleido (already in requirements).')

            dim_df = pd.melt(
                dfc, id_vars=['Market','URL','OverallAlignment'],
                value_vars=['PDI','IDV','UAI','MAS','LTO','IVR'],
                var_name='Dimension', value_name='Score'
            )
            figd = px.line(dim_df, x='Dimension', y='Score', color='URL', facet_col='Market', facet_col_wrap=3, markers=True, range_y=[0,1])
            figd.update_layout(margin=dict(l=10,r=10,t=10,b=10))
            st.plotly_chart(figd, use_container_width=True)
            try:
                pngd = figd.to_image(format='png')
                st.download_button('⬇ Download per-dimension comparison (PNG)', data=pngd, file_name='comparison_dimensions.png', mime='image/png')
            except Exception:
                pass

            st.subheader('Narrative hooks (who fits better where)')
            hooks = []
            for m in cols2:
                a = dfc[(dfc['Market']==m) & (dfc['URL']=='A')]['OverallAlignment'].iloc[0]
                b = dfc[(dfc['Market']==m) & (dfc['URL']=='B')]['OverallAlignment'].iloc[0]
                if a > b:
                    hooks.append(f'In {m}, URL A shows stronger overall fit ({a:.2f} vs {b:.2f}), aligning with Chapter-4 expectations for that market.')
                elif b > a:
                    hooks.append(f'In {m}, URL B shows stronger overall fit ({b:.2f} vs {a:.2f}); discuss which Chapter-4 drivers (e.g., UAI transparency) it satisfies better.')
                else:
                    hooks.append(f'In {m}, A and B are similar in overall fit ({a:.2f}).')
            st.markdown('\n'.join(f'- {h}' for h in hooks))

            st.download_button('⬇ Download comparison CSV', data=dfc.to_csv(index=False).encode('utf-8'), file_name='audit_comparison.csv', mime='text/csv')

        except Exception as e:
            st.error(f'Comparison failed: {e}')