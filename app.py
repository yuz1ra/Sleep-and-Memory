import random
import re
import time
import pandas as pd
import streamlit as st

# PAGE CONFIGURATION

st.set_page_config(
    page_title="Sleep & Memory Lab",
    page_icon="🧠",
    layout="wide"
)

# NEUROTECH DEVLAB BRANDING

st.markdown("""
<style>
.stApp {
    background: #FCF5F7;
    color: #392832;
}

[data-testid="stSidebar"] {
    background: #EFD9E2;
}

h1, h2, h3 {
    color: #79394F !important;
}

.stButton button, .stDownloadButton button {
    background: #79394F;
    color: white;
    border: none;
    border-radius: 8px;
    padding: 10px 20px;
}

[data-testid="stMetric"] {
    background: #EFD9E2;
    padding: 16px;
    border-radius: 12px;
}

[data-testid="stMetric"] * {
    color: #79394F !important;
}

.word-card {
    background: #EFD9E2;
    color: #79394F;
    padding: 20px;
    border-radius: 12px;
    text-align: center;
    font-size: 22px;
    font-weight: bold;
    margin-bottom: 10px;
}

.brand-header {
    background: #79394F;
    color: white;
    padding: 25px;
    border-radius: 12px;
    margin-bottom: 25px;
}

.brand-header h1 {
    color: white !important;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="brand-header">
    NEUROTECH DEVLAB | COGNITIVE NEUROSCIENCE
    <h1>Sleep & Memory Lab</h1>
    Exploring human memory and cognitive performance
</div>
""", unsafe_allow_html=True)

# SESSION STATE

s = st.session_state

if "memory_stage" not in s:
    s.memory_stage = "setup"

if "history" not in s:
    s.history = []

# NAVIGATION

st.sidebar.title("NeuroTech DevLab")

page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Research Overview",
        "Statistical Analysis",
        "Memory Experiment",
        "Research Findings"
    ]
)

st.sidebar.caption(
    "Cognitive Neuroscience Research Prototype"
)

# PAGE 1: HOME

if page == "Home":

    st.header("Understanding Human Memory")

    st.write("""
    Sleep and memory are important components of
    cognitive neuroscience.

    This interactive research prototype explores
    memory retention, recall delay and cognitive
    performance in young adults.
    """)

    a, b, c = st.columns(3)

    a.metric("Research Participants", 367)
    b.metric("Mean Sleep Duration", "8.21 hours")
    c.metric("Mean Study Recall", "13.13%")

    st.divider()

    st.subheader("Explore the Platform")

    st.write("""
    - Understand the original research.
    - Explore the statistical findings.
    - Participate in an interactive memory experiment.
    - Compare your personal memory performance.
    """)

    st.info(
        "Select Memory Experiment from the sidebar "
        "to participate."
    )

# PAGE 2: RESEARCH OVERVIEW

elif page == "Research Overview":

    st.header("Research Overview")

    st.subheader("Research Focus")

    st.write("""
    Investigating sleep, recall delay, test time
    and memory performance in young adults.
    """)

    a, b = st.columns(2)

    a.metric("Sample Size", 367)
    b.metric("Age Range", "18–25 years")

    st.subheader("Research Variables")

    variables = pd.DataFrame({
        "Variable": [
            "Sleep duration",
            "Recall delay",
            "Test time",
            "Memory recall"
        ],
        "Description": [
            "Duration of sleep",
            "Interval before memory retrieval",
            "Timing of memory assessment",
            "Percentage of information recalled"
        ]
    })

    st.dataframe(
        variables,
        hide_index=True
    )

    st.subheader("Interactive Prototype")

    st.write("""
    The memory experiment in this application is
    inspired by the research variables.

    It is an independent educational demonstration
    rather than a replication of the original study.
    """)

# PAGE 3: STATISTICAL ANALYSIS

elif page == "Statistical Analysis":

    st.header("Statistical Analysis")

    st.write("""
    The original research investigated differences
    in memory performance using analysis of variance
    (ANOVA).
    """)

    results = pd.DataFrame({
        "Effect": [
            "Recall delay",
            "Test time",
            "Delay × Test time"
        ],
        "F-statistic": [
            33.14,
            None,
            7.63
        ],
        "P-value": [
            "1.52e-08",
            "Not supplied",
            "0.006"
        ],
        "Result": [
            "Significant",
            "Not significant",
            "Significant"
        ]
    })

    st.dataframe(results, hide_index=True)

    st.divider()

    st.subheader("Recall Delay")

    st.success("Statistically significant")

    st.write("""
    Recall performance differed across retention
    intervals in the original research.
    """)

    st.subheader("Test Time")

    st.info("Not statistically significant")

    st.write("""
    The analysis did not establish a statistically
    significant main effect of test time.
    """)

    st.subheader("Interaction Effect")

    st.success("Statistically significant")

    st.write("""
    The relationship between recall delay and
    memory performance differed according to
    test time.
    """)

# PAGE 4: MEMORY EXPERIMENT

elif page == "Memory Experiment":

    st.header("Interactive Memory Experiment")

    st.caption(
        "Educational cognitive neuroscience experiment"
    )

    stages = {
        "setup": 0,
        "learn": 1,
        "distract": 2,
        "recall": 3,
        "results": 4
    }

    st.progress(stages[s.memory_stage] / 4)

    if st.button("Restart Experiment"):

        s.memory_stage = "setup"

        for key in list(s.keys()):
            if key.startswith("mem_"):
                del s[key]

        st.rerun()

    # STAGE 1: PARTICIPANT SETUP

    if s.memory_stage == "setup":

        st.subheader("Participant Information")

        st.write("""
        You will memorise 10 randomly selected words
        for 20 seconds before completing a short
        distraction task and recalling the words.
        """)

        age = st.number_input(
            "Age (0 = prefer not to say)",
            min_value=0,
            max_value=120,
            value=0
        )

        sleep = st.slider(
            "Hours slept last night",
            min_value=0.0,
            max_value=24.0,
            value=8.0,
            step=0.5
        )

        test_time = st.selectbox(
            "Time of experiment",
            ["Morning", "Afternoon", "Evening"]
        )

        delay = st.selectbox(
            "Retention interval (seconds)",
            [15, 30, 60]
        )

        st.caption(
            "Results are kept in your current app session."
        )

        if st.button("Start Memory Experiment"):

            s.mem_age = age
            s.mem_sleep = sleep
            s.mem_test_time = test_time
            s.mem_delay = delay

            word_bank = [
                "ocean", "velvet", "garden",
                "clock", "river", "silver",
                "apple", "candle", "cloud",
                "piano", "bridge", "lemon",
                "forest", "paper", "mirror",
                "basket", "tiger", "window",
                "flower", "stone", "chair",
                "bottle", "mountain", "coffee",
                "guitar", "diamond", "orange",
                "feather", "island", "book"
            ]

            s.mem_words = random.sample(
                word_bank, 10
            )

            s.mem_deadline = time.monotonic() + 20

            s.memory_stage = "learn"

            st.rerun()

    # STAGES 2 AND 3: TIMED EXPERIMENT

    @st.fragment(run_every=1)
    def timed_task():

        remaining = max(
            0,
            int(
                s.mem_deadline
                - time.monotonic()
                + 0.999
            )
        )

        if remaining == 0:

            if s.memory_stage == "learn":

                s.mem_deadline = (
                    time.monotonic()
                    + s.mem_delay
                )

                s.memory_stage = "distract"

            else:

                s.memory_stage = "recall"

            st.rerun()

        st.metric(
            "Seconds Remaining",
            remaining
        )

        # MEMORISATION

        if s.memory_stage == "learn":

            st.subheader("Memorise These Words")

            st.write(
                "Try to remember as many words as possible."
            )

            columns = st.columns(2)

            for i, word in enumerate(s.mem_words):

                with columns[i % 2]:

                    st.markdown(
                        f'<div class="word-card">'
                        f'{word.title()}</div>',
                        unsafe_allow_html=True
                    )

        # DISTRACTION TASK

        else:

            st.subheader("Distraction Task")

            st.write("""
            Count backwards from 100 in steps of 7.

            Continue until the countdown finishes.
            Do not rehearse the words.
            """)

            st.markdown("## 100 → 93 → 86 → ?")

            st.text_area(
                "Continue the number sequence",
                key="distraction_response"
            )

    if s.memory_stage in ["learn", "distract"]:

        timed_task()

    # STAGE 4: WORD RECALL

    elif s.memory_stage == "recall":

        st.subheader("Recall the Words")

        st.write("""
        Enter as many words as you can remember.

        Separate each word using a comma or space.
        """)

        with st.form("recall_form"):

            response = st.text_area(
                "Your remembered words",
                height=180
            )

            submitted = st.form_submit_button(
                "Calculate My Score"
            )

            if submitted:

                entered = set(
                    re.findall(
                        r"[a-z]+",
                        response.lower()
                    )
                )

                s.mem_correct = [
                    word for word in s.mem_words
                    if word in entered
                ]

                s.mem_extra = sorted(
                    entered - set(s.mem_words)
                )

                score = len(s.mem_correct)

                s.history.append({
                    "Attempt": len(s.history) + 1,
                    "Sleep (hours)": s.mem_sleep,
                    "Test time": s.mem_test_time,
                    "Delay (seconds)": s.mem_delay,
                    "Words recalled": score,
                    "Recall (%)": score * 10
                })

                s.memory_stage = "results"

                st.rerun()

    # STAGE 5: RESULTS

    elif s.memory_stage == "results":

        st.header("Your Memory Results")

        score = len(s.mem_correct)

        percentage = score * 10

        a, b, c = st.columns(3)

        a.metric(
            "Recall Accuracy",
            f"{percentage}%"
        )

        b.metric(
            "Words Recalled",
            f"{score}/10"
        )

        c.metric(
            "Words Missed",
            10 - score
        )

        st.progress(score / 10)

        st.divider()

        st.subheader("Experiment Conditions")

        st.write(
            f"Sleep duration: {s.mem_sleep} hours"
        )

        st.write(
            f"Test time: {s.mem_test_time}"
        )

        st.write(
            f"Retention interval: "
            f"{s.mem_delay} seconds"
        )

        st.subheader("Word Recall Breakdown")

        for word in s.mem_words:

            if word in s.mem_correct:

                st.success(
                    f"{word.title()} — Recalled"
                )

            else:

                st.warning(
                    f"{word.title()} — Missed"
                )

        st.write(
            "Additional words:",
            ", ".join(s.mem_extra) or "None"
        )

        st.info("""
        Your score represents the percentage of
        words correctly recalled during this task.

        It is not a clinical assessment and cannot
        be directly compared with the original
        research participants.
        """)

    # EXPERIMENT HISTORY

    if s.history:

        st.divider()

        st.header("Experiment History")

        history_df = pd.DataFrame(s.history)

        st.dataframe(
            history_df,
            hide_index=True
        )

        st.subheader("Personal Recall Performance")

        st.line_chart(
            history_df.set_index("Attempt")[
                "Recall (%)"
            ],
            color="#A65B76"
        )

        st.subheader("Recall by Retention Interval")

        delay_results = history_df.groupby(
            "Delay (seconds)"
        )["Recall (%)"].mean()

        st.bar_chart(
            delay_results,
            color="#79394F"
        )

        st.caption("""
        These graphs represent your own experiment
        attempts, not the original research data.
        Differences are descriptive and do not
        establish statistical significance.
        """)

        st.download_button(
            "Download My Results",
            data=history_df.to_csv(index=False),
            file_name="memory_experiment_results.csv",
            mime="text/csv"
        )

        if st.button("Clear Experiment History"):

            s.history = []

            st.rerun()

# PAGE 5: RESEARCH FINDINGS

elif page == "Research Findings":

    st.header("Research Findings")

    st.subheader("Key Conclusions")

    st.write("""
    1. Recall delay was significantly associated
       with differences in memory performance.

    2. Test time alone did not demonstrate a
       statistically significant main effect.

    3. The interaction between recall delay and
       test time was statistically significant.
    """)

    st.subheader("Scientific Limitations")

    st.write("""
    - The application is an educational prototype.
    - The word-recall task is not clinically validated.
    - Individual scores cannot be directly compared
      with the original research.
    - Repeated attempts may produce practice effects.
    - The results do not establish a causal effect
      of sleep duration on memory performance.
    - User-selected conditions do not establish
      statistically significant differences.
    """)

    st.subheader("Future Development")

    st.write("""
    Future research could investigate larger
    participant samples, standardised memory tasks,
    controlled sleep conditions and longer
    retention intervals.
    """)

# FOOTER

st.divider()

st.caption(
    "NeuroTech DevLab | Sleep & Memory Lab | "
    "Educational Research Prototype | 2026"
)