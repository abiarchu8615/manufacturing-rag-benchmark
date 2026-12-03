"""Display-only methodology summary; no analytical computations."""
import html

def render(st, c, justification):
    stages = [
        ('01','Research & data preparation','Manufacturing documentation, screening, extraction and SME validation','139 accepted questions'),
        ('02','Experimental design','Five two-level factors; Resolution V fractional factorial','16 configurations'),
        ('03','RAG execution','Indexing, retrieval, prompt construction and generation','2,223 / 2,224 successful runs'),
        ('04','Performance evaluation','RAGAS, MIRAGE, strict hallucination proxy and latency','Quality, robustness and efficiency'),
        ('05','Statistical inference','Question-clustered factorial analysis and multiplicity correction','90 primary hypotheses'),
        ('06','Configuration selection','Weighted decision framework, Pareto and sensitivity evidence','20 scenarios; 12 weight perturbations'),
    ]
    st.subheader('How the benchmark was achieved')
    st.caption('Research workflow aligned with CRISP-ML(Q) · stored results, not a new experiment')
    def card(n,title,desc,kpi):
        return '<div style="background:#fff;border:1px solid #dce5ef;border-top:4px solid #4578ad;border-radius:10px;padding:14px;min-height:148px;color:#173b63"><b>'+html.escape(n+' · '+title)+'</b><p style="font-size:14px;margin:10px 0">'+html.escape(desc)+'</p><strong style="color:#08776d">'+html.escape(kpi)+'</strong></div>'
    for offset in (0,3):
        cols=st.columns([5,1,5,1,5])
        for j,stage in enumerate(stages[offset:offset+3]):
            cols[j*2].markdown(card(*stage),unsafe_allow_html=True)
            if j<2: cols[j*2+1].markdown('<div style="text-align:center;padding-top:65px;color:#4578ad;font-size:26px">→</div>',unsafe_allow_html=True)
        st.markdown('<div style="text-align:center;color:#4578ad;font-size:24px">↓</div>',unsafe_allow_html=True)
    st.markdown(card('07','Selected configuration: '+str(c.configuration_id),' · '.join(str(c[k]) for k in ['A_slm','B_embedding','C_chunking','D_retrieval','E_prompting']),f'Stored composite score: {float(c.composite_score):.6f}'),unsafe_allow_html=True)
    st.caption(str(justification))
    st.info('Research selection is conditional on the original weights and available scores. Academic review and production approval remain outstanding.')
    with st.expander('Evidence behind the workflow'):
        st.write('D01 — experimental design; T01 — coverage; PRIMARY90 — primary inference; MIRAGE — robustness; T14 — rankings; T15 / D13 — sensitivity; T16 — selection rationale and limitations.')
        st.caption('Prototype implementation and subsequent security work are separate from the original benchmark.')
