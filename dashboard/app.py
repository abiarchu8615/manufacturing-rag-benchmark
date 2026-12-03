import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from loader import Evidence
from methodology import render
st.set_page_config(page_title='Manufacturing RAG Research Intelligence',layout='wide',initial_sidebar_state='collapsed')
st.markdown('''<style>.block-container{max-width:1600px;padding:1.4rem 2rem 1rem} [data-testid="stMetric"]{background:white;border:1px solid #dce5ef;border-radius:10px;padding:12px} [data-testid="stMetricValue"]{font-size:28px} [data-testid="stVerticalBlockBorderWrapper"]{background:white;border-radius:12px} h1,h2,h3{color:#173b63} div[data-testid="stRadio"] label{font-weight:600} </style>''',unsafe_allow_html=True)
e=Evidence()
PAGES=['Overview','Experiment','Performance','Statistics','Decision','Evidence']
METRICS={'faithfulness_custom_v2':'Faithfulness','answer_relevancy':'Answer relevance','context_precision':'Context precision','context_recall':'Context recall','hallucination_rate_pct':'Strict hallucination proxy (%)','response_time_valid_seconds':'Response time (s)'}
NAVY='#173B63'; BLUE='#4578AD'; TEAL='#0E9185'
def frame(i): return pd.DataFrame(e.table(i))
def num(d,*cols):
 d=d.copy()
 for c in cols:d[c]=pd.to_numeric(d[c],errors='raise')
 return d

def plot(f,key,height=270):
 f.update_layout(height=height,margin=dict(l=12,r=12,t=18,b=12),paper_bgcolor='white',plot_bgcolor='white',font=dict(color=NAVY,size=12),showlegend=False)
 f.update_xaxes(gridcolor='#e5ebf3');f.update_yaxes(gridcolor='#e5ebf3');st.plotly_chart(f,use_container_width=True,key=key)
def bars(d,x,y,key,horizontal=False):
 d=num(d,y); f=px.bar(d,x=y if horizontal else x,y=x if horizontal else y,orientation='h' if horizontal else 'v',color_discrete_sequence=[BLUE]);
 if x=='configuration_id':f.update_traces(marker_color=[TEAL if v=='C02' else BLUE for v in d[x]])
 if horizontal:f.update_yaxes(autorange='reversed')
 plot(f,key)
def kpis(items):
 for c,(label,value) in zip(st.columns(len(items)),items):c.metric(label,value)
def source(i,key):
 with st.expander('Source and SHA-256 · '+i):
  st.write(e.entries[i]['role']);st.code(e.entries[i]['source']);st.code(e.entries[i]['sha256'])
  if i not in ['thesis_locator_register','dashboard_evidence_authority_register']:st.download_button('Download original evidence',e.read(i),e.entries[i]['file'],key=key)
def table(ids,key):
 i=st.selectbox('Evidence table',ids,format_func=lambda x:x+' · '+e.entries[x]['role'],key=key);d=frame(i)
 if i=='thesis_locator_register':d=d[d.id!='RQ7']
 if i=='dashboard_evidence_authority_register':d=d[~d.astype(str).apply(lambda c:c.str.contains('prototype|stage.?9',case=False,regex=True)).any(axis=1)]
 for c in ['metric','configuration_id','scenario_id']:
  if c in d and d[c].nunique()>1:
   v=st.selectbox(c.replace('_',' ').title(),['All']+list(d[c].unique()),key=key+c)
   if v!='All':d=d[d[c]==v]
 st.dataframe(d,height=280,hide_index=True,use_container_width=True);source(i,key+'src')
def figure(ids,key):
 i=st.selectbox('Publication figure',ids,key=key);st.image(e.read(i),use_container_width=True);st.caption('Original protected figure; full plotted-value verification outstanding.');source(i,key+'src')
def main():
 rank=frame('T14');c=rank[rank.configuration_id=='C02'].iloc[0];cov=frame('T01');live=e.json('live_protection_report');report=e.json('readiness_report');m=frame('MIRAGE').iloc[0];p=frame('PRIMARY90')
 st.markdown('<div style="background:#142b46;color:white;padding:16px 22px;border-radius:12px"><span style="font-size:24px;font-weight:700">Manufacturing RAG Research Intelligence</span><br><span style="color:#c2d5ea">Benchmark evaluation & configuration decision framework · V2.5</span></div>',unsafe_allow_html=True)
 page=st.radio('Research navigation',PAGES,horizontal=True,label_visibility='collapsed');st.caption('Restricted read-only development · Academic '+report['gate']+' · Supervisor pending · Production not approved')
 if page=='Overview':
  kpis([('Benchmark questions','139'),('Configurations',len(rank)),('Successful runs','2,223 / 2,224'),('Selected configuration',c.configuration_id)])
  render(st,c,frame('T16').iloc[0].justification)
  a,b=st.columns(2)
  with a,st.container(border=True):
   st.subheader('Configuration ranking');bars(rank,'configuration_id','composite_score','rank',True)
  with b,st.container(border=True):
   st.subheader('Evaluation coverage');bars(cov,'metric','coverage_pct','cov',True);st.caption('2,224 planned observations; stored percentages.')
  a,b=st.columns(2)
  with a,st.container(border=True):
   st.subheader('MIRAGE robustness');bars(pd.DataFrame({'Condition':['Base','Oracle','Mixed'],'Accuracy (%)':[m[k] for k in ['base_accuracy_pct','oracle_accuracy_pct','mixed_accuracy_pct']]}),'Condition','Accuracy (%)','mirage')
  with b,st.container(border=True):
   st.subheader('Selection stability');st.metric('Stored weighted score',f'{float(c.composite_score):.6f}');st.write(frame('T16').iloc[0].justification);st.write(frame('T16').iloc[0].limitation)
  with st.expander('Recommended architecture and research objectives'):
   kpis([(k.split('_',1)[1].title(),c[k]) for k in ['A_slm','B_embedding','C_chunking','D_retrieval','E_prompting']]);table(['thesis_locator_register'],'rq')
 elif page=='Experiment':
  kpis([('Factors',5),('Levels per factor',2),('Configurations',16),('Questions',139)])
  a,b=st.columns(2)
  with a,st.container(border=True):
   st.subheader('Experimental methodology');st.write('Validated benchmark → Resolution V fractional factorial design → 2,224 planned observations → evaluation → inference → MCDA selection');st.caption('2,223 successful generations. Corpus provenance mapping incomplete.');table(['D01'],'design')
  with b,st.container(border=True):
   st.subheader('Metric-specific coverage');bars(cov,'metric','complete_matched_questions','matched',True);st.caption('Complete matched questions; denominator 139.');table(['T01'],'coverage')
 elif page=='Performance':
  a,b=st.columns(2);cfg=a.selectbox('Configuration',list(rank.configuration_id));metric=b.selectbox('Metric',list(METRICS),format_func=METRICS.get);r=rank[rank.configuration_id==cfg].iloc[0]
  kpis([(METRICS[k],f'{float(r[k]):.3f}') for k in list(METRICS)[:4]])
  a,b=st.columns(2)
  with a,st.container(border=True):
   st.subheader('Performance profile');ks=list(METRICS)[:4];f=go.Figure(go.Scatterpolar(r=[float(r[k]) for k in ks]+[float(r[ks[0]])],theta=[METRICS[k] for k in ks]+[METRICS[ks[0]]],fill='toself',line_color=TEAL));f.update_layout(polar=dict(radialaxis=dict(range=[0,1])));plot(f,'radar')
  with b,st.container(border=True):
   st.subheader(METRICS[metric]);bars(rank,'configuration_id',metric,'metric',True)
  with st.expander('MIRAGE and detailed performance evidence'):table(['MIRAGE','T14','D07','D08'],'perf')
 elif page=='Statistics':
  kpis([('Primary hypotheses',90),('FDR significant',int((p.significant_fdr=='True').sum())),('Holm significant',int((p.significant_holm=='True').sum())),('Robust effects',int((p.robust_effect=='True').sum()))]);st.caption('Counts of stored flags; overlapping categories. Primary question-clustered factorial; matched supplementary; independent-group exploratory.')
  groups={'Primary · 90':['PRIMARY90'],'Historical · 75':['T12A','T12B','D11','D12'],'Assumptions':['T02A','T02B','D04'],'Exploratory':['T03','T04','D02','D03'],'Matched & effects':['T05','T06','T07','T08','T09','T10','T11','D05','D06'],'Triangulation':['T13']};g=st.radio('Analysis family',list(groups),horizontal=True)
  a,b=st.columns([1,1])
  with a,st.container(border=True):
   if g=='Primary · 90':
    q=st.selectbox('Primary metric',list(p.metric.unique()));d=num(p[p.metric==q],'factorial_effect','ci_lower','ci_upper');f=go.Figure(go.Scatter(x=d.factorial_effect,y=d.term,mode='markers',marker_color=TEAL,error_x=dict(type='data',symmetric=False,array=d.ci_upper-d.factorial_effect,arrayminus=d.factorial_effect-d.ci_lower)));f.add_vline(x=0,line_dash='dash');plot(f,'forest',330);st.caption('Stored estimates and interval endpoints; display offsets only.')
   else:figure({'Historical · 75':['F11'],'Assumptions':['F02'],'Exploratory':['F03'],'Matched & effects':['F04','F05','F06','F07','F08','F09','F10'],'Triangulation':['F12']}[g],'statfig')
  with b,st.container(border=True):table(groups[g],'stat'+g)
 elif page=='Decision':
  kpis([('Recommended','C02'),('Weighted score',f'{float(c.composite_score):.6f}'),('Sensitivity wins','18 / 20')]);a,b=st.columns(2)
  with a,st.container(border=True):
   st.subheader('Decision weights');w=frame('D10');w=w[w.scenario_id=='baseline'].iloc[0];bars(pd.DataFrame({'Criterion':[METRICS.get(k,'Strict hallucination proxy') for k in w.index if k!='scenario_id'],'Weight':[w[k] for k in w.index if k!='scenario_id']}),'Criterion','Weight','weights',True)
  with b,st.container(border=True):
   st.subheader('Composite score vs latency');d=num(rank,'response_time_valid_seconds','composite_score');f=px.scatter(d,x='response_time_valid_seconds',y='composite_score',text='configuration_id',color_discrete_sequence=[BLUE]);f.update_traces(textposition='top center',marker_size=10);plot(f,'trade');st.caption('Not F14 or a recalculated Pareto frontier.')
  st.write(frame('T16').iloc[0].limitation)
  with st.expander('Ranking, Pareto and sensitivity evidence'):table(['T14','T15','T16','D09','D10','D13','D16'],'decision')
 elif page=='Evidence':
  kpis([('Original figures',15),('Reconciled values','337 / 337'),('Inherited protection',f"{live['passed']}/{live['total_assets']}")]);a,b=st.columns([1,1])
  with a,st.container(border=True):figure([f'F{i:02}' for i in range(1,16)],'gallery')
  with b,st.container(border=True):
   st.subheader('Academic governance');st.write('Academic REVIEW_REQUIRED · Supervisor pending · Production not approved');st.write('Full plotted-value verification and semantic reconciliation incomplete. Chapter 1.5 methodology alignment pending.');table(['T17','acceptance_checklist','semantic_reconciliation_register','figure_review_register','dashboard_evidence_authority_register','live_protection_register'],'gov')
 st.caption('Read-only research evidence · No statistical recalculation · 922 inherited protection records, not a new live audit.')
if __name__=='__main__':main()
