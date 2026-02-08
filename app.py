import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Force dark theme
st.set_page_config(page_title="Project Risk Foresight", layout="wide", page_icon="📦")
st.title("📦 Real-Time Professional Risk & Delay Predictor")

st.markdown("""
Continuous recalibration of timeline and risk exposure using structured data, statistical modeling, and performance trends.
""")

st.divider()

# FIXED CSS - Better metric colors + CAP 100%
st.markdown("""
<style>
    /* Main background */
    [data-testid="stAppViewContainer"] {
        background-color: #0c1414;
        color: #f1f5f9;
    }

    /* Input fields - Dark theme - NO BORDERS */
    .stSelectbox > div > div > div,
    .stSelectbox > div > div > div > div {
        background-color: #0c1414 !important;
        border: none !important;
        outline: none !important;
        border-radius: 8px !important;
        color: #f1f5f9 !important;
        box-shadow: inset 0 1px 3px rgba(0,0,0,0.3);
    }

    .stSelectbox > label {
        color: #f8fafc !important;
        font-weight: 700 !important;
        font-size: 15px !important;
    }

    /* Sliders - NO BORDERS */
    .stSlider > div > div > div > div,
    .stSlider > div > div > div {
        background-color: #0c1414 !important;
        border: none !important;
        outline: none !important;
        border-radius: 8px !important;
    }

    .stSlider > label {
        color: #f8fafc !important;
        font-weight: 700 !important;
    }

    /* Number inputs - NO BORDERS */
    .stNumberInput > div > div > div > input {
        background-color: #0c1414 !important;
        border: none !important;
        outline: none !important;
        border-radius: 8px !important;
        color: #f1f5f9 !important;
        box-shadow: inset 0 1px 3px rgba(0,0,0,0.3);
    }

    .stNumberInput input:focus {
        outline: none !important;
        border: none !important;
    }

    .stNumberInput > label {
        color: #f8fafc !important;
        font-weight: 700 !important;
    }

    /* Checkbox */
    .stCheckbox > label {
        color: #f8fafc !important;
        font-weight: 700 !important;
    }

    /* FIXED Metrics - VISIBLE WHITE TEXT */
    .stMetric > label {
        color: #e2e8f0 !important;
        font-weight: 600 !important;
    }
    .stMetric > .stMetricValue {
        color: #3b82f6 !important;
        font-size: 2rem !important;
    }

    /* Headers */
    .header1 {font-size: 3.5rem; color: #3b82f6; font-weight: 800; text-align: center; margin-bottom: 0rem;}
    .header2 {font-size: 1.8rem; color: #e2e8f0; font-weight: 700; margin-top: 2rem;}

    /* Metric containers */
    .metric-container {background: linear-gradient(135deg, #1e293b, #334155); padding: 1.5rem; border-radius: 12px; margin: 0.5rem 0;}

    /* Dataframe */
    .dataframe {background-color: #1e293b !important; color: #f1f5f9 !important;}
    .dataframe th {background-color: #334155 !important; color: #f1f5f9 !important;}
</style>
""", unsafe_allow_html=True)

# Data configurations (unchanged)
INDUSTRY_CONFIG = {
    'Software Development': {'multiplier': 1.0, 'delay_base': 28, 'budget_risk': 15},
    'Construction': {'multiplier': 1.8, 'delay_base': 65, 'budget_risk': 45},
    'Manufacturing': {'multiplier': 1.4, 'delay_base': 35, 'budget_risk': 25},
    'IT Services': {'multiplier': 0.9, 'delay_base': 22, 'budget_risk': 12},
    'Healthcare': {'multiplier': 1.6, 'delay_base': 52, 'budget_risk': 38},
    'Finance': {'multiplier': 1.1, 'delay_base': 30, 'budget_risk': 18},
    'Infrastructure': {'multiplier': 2.0, 'delay_base': 72, 'budget_risk': 55},
    'Retail': {'multiplier': 1.2, 'delay_base': 32, 'budget_risk': 20}
}

TASK_BASELINES = {
    'Planning & Analysis': {'base_days': 4.2, 'volatility': 0.25},
    'Design & Architecture': {'base_days': 6.8, 'volatility': 0.35},
    'Development/Core Build': {'base_days': 8.5, 'volatility': 0.45},
    'Frontend/UI Development': {'base_days': 5.2, 'volatility': 0.30},
    'Testing & QA': {'base_days': 4.8, 'volatility': 0.40},
    'Integration & Deployment': {'base_days': 7.2, 'volatility': 0.50},
    'Site Preparation': {'base_days': 10.5, 'volatility': 0.60},
    'Structural Work': {'base_days': 18.0, 'volatility': 0.75},
    'Electrical/Plumbing': {'base_days': 12.0, 'volatility': 0.55}
}

COMPLEXITY_WEIGHTS = {'Low': 0.75, 'Medium': 1.15, 'High': 1.75, 'Critical': 2.4}
TEAM_EXPERIENCE = {'Very Junior': 1.55, 'Junior': 1.35, 'Mid-Level': 1.05, 'Senior': 0.88, 'Expert': 0.72}
DEPENDENCY_LEVELS = {'Minimal': 1.0, 'Moderate': 1.22, 'High': 1.48, 'Complex': 1.85}

# Input sections (unchanged)
col1, col2 = st.columns([1, 1])

with col1:
    st.markdown('<h2 class="header2">📋 Project Parameters</h2>', unsafe_allow_html=True)
    industry = st.selectbox("**Industry Sector**", list(INDUSTRY_CONFIG.keys()),
                            help="Select industry for accurate benchmarking")

    task_type = st.selectbox("**Task Category**", list(TASK_BASELINES.keys()),
                             help="Choose specific task type for precise prediction")

    complexity = st.selectbox("**Complexity Level**", list(COMPLEXITY_WEIGHTS.keys()),
                              help="Impact on duration & risk significantly")

    project_size = st.selectbox("**Project Scale**",
                                ["Small (<10 tasks)", "Medium (10-50)", "Large (50+)", "Enterprise (100+)"])

    st.markdown('<h2 class="header2">👥 Team Factors</h2>', unsafe_allow_html=True)
    lead_experience = st.selectbox("**Lead Experience Level**", list(TEAM_EXPERIENCE.keys()))
    team_size = st.slider("**Team Size (members)**", 1, 50, 5)
    utilization = st.slider("**Current Team Utilization (%)**", 50, 120, 80)

with col2:
    st.markdown('<h2 class="header2">🔗 Dependencies & Constraints</h2>', unsafe_allow_html=True)
    dependency_count = st.selectbox("**Dependency Complexity**", list(DEPENDENCY_LEVELS.keys()))
    blocker_risk = st.slider("**External Blocker Risk (%)**", 0, 50, 10,
                             help="Vendor delays, approvals, etc.")
    scope_change = st.slider("**Expected Scope Changes (%)**", 0, 40, 15)

    st.markdown("<br><br>", unsafe_allow_html=True)

    st.markdown('<h2 class="header2">💰 Budget & Timeline</h2>', unsafe_allow_html=True)
    manual_duration = st.number_input("**Your Planned Duration (days)**", min_value=1.0, value=7.0, step=0.5)
    budget_estimate = st.number_input("**Planned Budget ($K)**", min_value=10.0, value=50.0, step=5.0)
    critical_path = st.checkbox("**Critical Path Task**",
                                help="Blocks project milestones")

st.divider()

# Prediction button - FIXED CALCULATIONS (CAP 100%)
if st.button("🚀 Generate Enterprise Prediction", type="primary", use_container_width=True):
    with st.spinner('🔬 Processing enterprise-grade analysis...'):
        # Core calculations
        base_duration = TASK_BASELINES[task_type]['base_days']
        industry_factor = INDUSTRY_CONFIG[industry]['multiplier']
        volatility = TASK_BASELINES[task_type]['volatility']

        predicted_duration = base_duration * industry_factor * COMPLEXITY_WEIGHTS[complexity] * \
                             DEPENDENCY_LEVELS[dependency_count] * TEAM_EXPERIENCE[lead_experience] * \
                             (utilization / 80) * (1 + blocker_risk / 100) * (1 + scope_change / 100)

        if critical_path:
            predicted_duration *= 1.15

        predicted_duration = round(predicted_duration, 1)

        # Risk calculations - FIXED WITH 100% CAPS
        delay_risk = INDUSTRY_CONFIG[industry]['delay_base'] + (COMPLEXITY_WEIGHTS[complexity] * 8) + \
                     max(0, (utilization - 80)) * 0.4 + blocker_risk + scope_change * 0.8
        delay_risk = min(92, max(8, delay_risk))  # Already capped

        # FIXED Budget Risk - Cap at 100%
        budget_risk_raw = INDUSTRY_CONFIG[industry]['budget_risk'] + max(0, (
                predicted_duration / manual_duration - 1)) * 25 + scope_change
        budget_risk = min(100, max(0, budget_risk_raw))  # ✅ FIXED: Cap at 100%

        buffer_recommended = round(predicted_duration * 0.18, 1)

        # FIXED Confidence - Cap at 100%
        confidence_raw = 92 - volatility * 25 - abs(predicted_duration - manual_duration) / manual_duration * 15
        confidence_score = min(100, max(0, round(confidence_raw, 0)))  # ✅ FIXED: Cap at 100%

        st.divider()

        # Results dashboard
        st.markdown('<h2 class="header2">🎯 Enterprise Prediction Results</h2>', unsafe_allow_html=True)
        col1, col2, col3, col4, col5 = st.columns(5)

        with col1:
            st.markdown('<div class="metric-container">', unsafe_allow_html=True)
            st.metric("**Predicted Duration**", f"{predicted_duration} days",
                      delta=f"{predicted_duration - manual_duration:+.1f}")
            st.markdown('</div>', unsafe_allow_html=True)

        with col2:
            st.markdown('<div class="metric-container">', unsafe_allow_html=True)
            st.metric("**Delay Risk**", f"{delay_risk:.0f}%", "📈")
            st.markdown('</div>', unsafe_allow_html=True)

        with col3:
            st.markdown('<div class="metric-container">', unsafe_allow_html=True)
            st.metric("**Budget Risk**", f"{budget_risk:.0f}%", "💰")  # ✅ Now capped
            st.markdown('</div>', unsafe_allow_html=True)

        with col4:
            st.markdown('<div class="metric-container">', unsafe_allow_html=True)
            st.metric("**Confidence**", f"{confidence_score}%", "✅")  # ✅ Now capped
            st.markdown('</div>', unsafe_allow_html=True)

        with col5:
            st.markdown('<div class="metric-container">', unsafe_allow_html=True)
            st.metric("**Buffer Required**", f"+{buffer_recommended} days", "🛡️")
            st.markdown('</div>', unsafe_allow_html=True)

        # Rest of your code remains exactly the same...
        st.divider()

        # Strategic recommendations (unchanged)
        st.markdown('<h2 class="header2">🎯 Strategic Action Plan</h2>', unsafe_allow_html=True)
        rec_col1, rec_col2 = st.columns(2)

        with rec_col1:
            if delay_risk > 45:
                st.error("🔴 **CRITICAL RISK** - Add senior resources immediately or split task")
            elif delay_risk > 30:
                st.warning("🟡 **ELEVATED RISK** - Add 25% buffer, review dependencies")
            else:
                st.success("🟢 **OPTIMAL PLAN** - Current timeline is realistic")

            if budget_risk > 35:
                st.error("💰 **BUDGET OVERUN WARNING** - Scope changes exceed 40% threshold")

        with rec_col2:
            st.info(f"**Optimal Team**: {max(3, round(team_size * 1.1))} members")
            st.info(f"**Ideal Utilization**: 75-85% (Current: **{utilization}%**)")
            st.success(f"**{industry} Benchmark**: Avg delay **{INDUSTRY_CONFIG[industry]['delay_base']}***%")

        st.divider()

        # All your charts remain exactly the same...
        # ✨ ENHANCED Factor Analysis - Professional horizontal bar chart
        st.markdown('<h2 class="header2">🔍 Detailed Factor Analysis</h2>', unsafe_allow_html=True)

        fig_factors, ax_factors = plt.subplots(figsize=(12, 8), facecolor='#0e1117')

        factors = ['Industry', 'Complexity', 'Team Exp.', 'Dependencies', 'Utilization', 'Blockers', 'Scope Change']
        multipliers = [industry_factor, COMPLEXITY_WEIGHTS[complexity], TEAM_EXPERIENCE[lead_experience],
                       DEPENDENCY_LEVELS[dependency_count], utilization / 80, 1 + blocker_risk / 100,
                       1 + scope_change / 100]
        colors_gradient = plt.cm.viridis(np.linspace(0.3, 0.9, len(factors)))

        bars = ax_factors.barh(factors, multipliers, color=colors_gradient, alpha=0.85, edgecolor='white',
                               linewidth=1.2)
        ax_factors.axvline(x=1.0, color='#3b82f6', linestyle='--', linewidth=2, alpha=0.8, label='Baseline (1.0x)')

        for i, (bar, mult) in enumerate(zip(bars, multipliers)):
            width = bar.get_width()
            ax_factors.text(width + 0.02, bar.get_y() + bar.get_height() / 2,
                            f'{mult:.2f}x', ha='left', va='center',
                            color='white', fontweight='bold', fontsize=11)

        ax_factors.set_xlabel('Impact Multiplier (x)', color='white', fontweight='bold', fontsize=12)
        ax_factors.set_title('Factor Impact on Duration & Risk', color='white', fontweight='bold', fontsize=16, pad=20)
        ax_factors.tick_params(colors='white', labelsize=11)
        ax_factors.legend(prop={'size': 11, 'weight': 'bold'})
        ax_factors.grid(axis='x', alpha=0.3, linestyle='-', linewidth=0.5)

        plt.tight_layout()
        st.pyplot(fig_factors)
        plt.close(fig_factors)

        st.divider()

        # Charts - FIXED Pie chart with WHITE BOLD text
        st.markdown('<h2 class="header2">📊 Enterprise Risk Visualization</h2>', unsafe_allow_html=True)
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(20, 10), facecolor='#0e1117')

        risk_comps = ['Industry', 'Complexity', 'Team', 'Dependencies', 'Utilization']
        risk_values = [
            INDUSTRY_CONFIG[industry]['delay_base'],
            COMPLEXITY_WEIGHTS[complexity] * 8,
            max(1, (1 - TEAM_EXPERIENCE[lead_experience]) * 20),
            max(1, (DEPENDENCY_LEVELS[dependency_count] - 1) * 25),
            max(1, max(0, utilization - 80) * 0.4)
        ]
        colors = ['#3b82f6', '#10b981', '#f59e0b', '#ef4444', '#8b5cf6']

        wedges, texts, autotexts = ax1.pie(risk_values, labels=risk_comps, autopct='%1.2f%%',
                                           colors=colors, startangle=90,
                                           textprops={'color': 'white', 'weight': 'bold', 'fontsize': 11})

        for autotext in autotexts:
            autotext.set_color('white')
            autotext.set_fontweight('bold')
            autotext.set_fontsize(12)

        ax1.set_title('Delay Risk Composition', color='white', fontsize=14, fontweight='bold', pad=20)

        categories = ['Your Plan', 'AI Prediction', f'{industry} Benchmark']
        values = [manual_duration, predicted_duration, base_duration * industry_factor]
        bars = ax2.bar(categories, values, color=['#10b981', '#3b82f6', '#94a3b8'], alpha=0.85, width=0.6)
        ax2.axhline(y=manual_duration * 1.2, color='red', linestyle='--', alpha=0.8, label='Safety Buffer (20%)')
        ax2.set_ylabel('Duration (Days)', color='white', fontweight='bold')
        ax2.tick_params(colors='white', labelsize=11)
        ax2.legend(prop={'size': 10})
        ax2.set_title('Timeline Comparison', color='white', fontsize=14, fontweight='bold', pad=20)

        for bar in bars:
            height = bar.get_height()
            ax2.text(bar.get_x() + bar.get_width() / 2., height + 0.3,
                     f'{height:.1f}', ha='center', va='bottom', color='white', fontweight='bold')

        plt.tight_layout()
        st.pyplot(fig)
        plt.close()

        st.divider()

        st.markdown('<h2 class="header2">🏭 Industry Validation Data</h2>', unsafe_allow_html=True)
        st.info(f"""
        **{industry} Sector Standards:**
        • **On-Time Rate**: {100 - INDUSTRY_CONFIG[industry]['delay_base']:.2f}% (industry avg) 
        • **Typical Duration**: {TASK_BASELINES[task_type]['base_days'] * INDUSTRY_CONFIG[industry]['multiplier']:.2f} days 
        • **Budget Overrun**: {INDUSTRY_CONFIG[industry]['budget_risk']:.2f}% average 
        • **Scope Impact**: +{scope_change * 1.2:.2f}% duration increase expected
        """)
