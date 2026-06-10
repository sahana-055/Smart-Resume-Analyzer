import streamlit as st
import json
from analyzer.parser import extract_text_from_file
from analyzer.ai import (
    analyze_resume, suggest_improvements, match_jobs,
    generate_interview_questions, career_roadmap, generate_report
)
from db import save_analysis
import plotly.graph_objects as go

st.set_page_config(page_title='Smart Resume Analyzer', layout='wide')

# Load custom CSS
with open('assets/styles.css') as f:
    st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

# Sidebar navigation
st.sidebar.title('Smart Resume Analyzer')
mode = st.sidebar.radio('Navigate', ['Landing', 'Dashboard', 'My Reports', 'Settings'])

if mode == 'Landing':
    col1, col2 = st.columns([6,4])
    with col1:
        st.markdown('<h1 class="hero">Transform Your Resume into a Job-Winning Profile with AI</h1>', unsafe_allow_html=True)
        st.write('Upload your resume to get an ATS score, skill gap analysis, AI suggestions, and a career roadmap.')
        st.button('Analyze Resume', key='hero_btn')
        st.markdown('''
        <div class="features">
            <div class="feature"><strong>Fast</strong><p>Quick ATS-style scoring</p></div>
            <div class="feature"><strong>Smart</strong><p>AI-powered suggestions</p></div>
            <div class="feature"><strong>Actionable</strong><p>Career roadmap & interview prep</p></div>
        </div>
        ''', unsafe_allow_html=True)
    with col2:
        st.markdown('<div class="card glass"><h3>ATS Score Preview</h3><div class="ats-preview">86</div></div>', unsafe_allow_html=True)

    st.markdown('---')
    st.subheader('Trusted by recruiters')
    st.write('Testimonials placeholder — real testimonials will appear here.')

elif mode == 'Dashboard':
    st.header('Resume Analyzer')
    uploaded = st.file_uploader('Drag and drop a resume (PDF or DOCX)', type=['pdf','docx','txt'])
    if uploaded is not None:
        with st.spinner('Extracting text...'):
            text = extract_text_from_file(uploaded)
        st.success('Text extracted')
        # Show preview
        with st.expander('Resume Preview'):
            st.write(text[:600]+'...' if len(text)>600 else text)

        # Run analysis
        with st.spinner('Analyzing...'):
            analysis = analyze_resume(text)
            suggestions = suggest_improvements(text)
            jobs = match_jobs(text)
            interview = generate_interview_questions(text)
            roadmap = career_roadmap(text, dream_role=None)
            report_bytes = generate_report(analysis)

        # Save analysis to DB (non-blocking)
        save_analysis(analysis)

        # Layout: ATS meter + breakdown
        c1, c2 = st.columns([3,7])
        with c1:
            st.subheader('ATS Score')
            score = analysis.get('ats_score', 50)
            fig = go.Figure(go.Indicator(
                mode='gauge+number',
                value=score,
                gauge={'axis':{'range':[0,100]}, 'bar':{'color':'#7b61ff'}},
                domain={'x':[0,1],'y':[0,1]}
            ))
            st.plotly_chart(fig, use_container_width=True)
            st.metric('Pass/Fail', 'Pass' if score>=60 else 'Fail')
        with c2:
            st.subheader('Score Breakdown')
            bd = analysis.get('breakdown', {})
            for k,v in bd.items():
                st.write(f"**{k}**: {v}%")
                st.progress(int(v))

        st.markdown('---')
        st.subheader('Skill Gap Analysis')
        cols = st.columns(3)
        with cols[0]:
            st.write('Detected Skills')
            for s in analysis.get('skills', [])[:10]:
                st.write('- ' + s)
        with cols[1]:
            st.write('Missing Skills')
            for s in analysis.get('missing_skills', [])[:10]:
                st.write('- ' + s)
        with cols[2]:
            st.write('Recommended Skills')
            for s in analysis.get('recommended_skills', [])[:10]:
                st.write('- ' + s)

        st.markdown('---')
        st.subheader('AI Suggestions')
        for sug in suggestions[:6]:
            st.write('- ' + sug)

        st.markdown('---')
        st.subheader('Job Role Matching')
        for job in jobs[:6]:
            st.write(f"{job['role']} — Match: {job['match']}%")

        st.markdown('---')
        st.subheader('Interview Prep')
        if st.button('Download Preparation Guide'):
            st.download_button('Download Guide', data='Interview guide placeholder', file_name='prep_guide.txt')
        for q in interview.get('behavioral', [])[:5]:
            st.write('- ' + q)

        st.markdown('---')
        st.subheader('Career Roadmap')
        st.write('Estimated timeline: ' + roadmap.get('timeline','6 months'))
        for step in roadmap.get('path',[]) :
            st.write('- ' + step)

        st.markdown('---')
        st.subheader('Final Report')
        st.download_button('Download PDF Report', data=report_bytes, file_name='analysis_report.json')

elif mode == 'My Reports':
    st.header('Saved Reports')
    st.write('Reports listing coming soon (saved to local SQLite).')

else:
    st.header('Settings')
    st.write('Dark mode is supported via the UI selector in the top-right Streamlit menu.')
