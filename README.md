# Real-Time Project Risk & Delay Predictor

Try it out now !! 
https://project-risk-delay-prediction.streamlit.app/

A Streamlit app that predicts task duration, delay risk, and budget risk for a project based on industry, complexity, team, and dependency inputs. Built with Python, NumPy, and Matplotlib.

## What it does

You fill in a set of project parameters — industry, task type, complexity, team experience, dependencies, utilization, planned duration/budget — and the app:

- Predicts a realistic task duration using weighted multipliers for each factor
- Calculates delay risk and budget risk as percentages, capped at sane limits
- Gives a confidence score for the prediction based on task volatility and how far it is from your manual estimate
- Recommends a time buffer to add to your plan
- Generates an action plan (e.g. flags critical risk, suggests ideal team size/utilization)
- Visualizes which factors are driving the prediction, and compares your plan against the AI prediction and the industry benchmark

## How it works

The prediction isn't a trained ML model — it's a transparent, multiplier-based formula so every number can be traced back to an input:

```
predicted_duration = base_days(task)
                    × industry_multiplier
                    × complexity_weight
                    × dependency_weight
                    × team_experience_weight
                    × (utilization / 80)
                    × (1 + blocker_risk%)
                    × (1 + scope_change%)
                    × (1.15 if critical path)
```

Each input maps to a lookup table:

| Factor | Examples |
|---|---|
| Industry | Software Dev, Construction, Healthcare, Infrastructure, etc. — each with its own base delay rate and budget risk |
| Task category | Planning, Design, Development, Testing, Deployment, Site Prep, Structural Work, etc. — each with a base duration and volatility |
| Complexity | Low → Critical, weighted 0.75x to 2.4x |
| Team experience | Very Junior → Expert, weighted 1.55x to 0.72x |
| Dependency level | Minimal → Complex, weighted 1.0x to 1.85x |

Delay risk, budget risk, and confidence are each computed from a combination of these same factors, then clamped to a realistic percentage range so nothing shows above 100% or below a sensible floor.

## Tech stack

- Python
- Streamlit
- NumPy
- Matplotlib

## Running it locally

```bash
git clone https://github.com/<your-username>/project-risk-delay-predictor.git
cd project-risk-delay-predictor

pip install streamlit numpy matplotlib pandas
streamlit run app.py
```

Then open `http://localhost:8501`, fill in the project parameters, and click **Generate Enterprise Prediction**.

## Inputs

- **Industry sector** — sets baseline delay and budget risk benchmarks
- **Task category** — sets base duration and volatility
- **Complexity level**, **project scale**
- **Lead experience**, **team size**, **team utilization %**
- **Dependency complexity**, **external blocker risk %**, **expected scope change %**
- **Your planned duration**, **planned budget**, and whether it's a critical path task

## Outputs

- Predicted duration (with delta vs your manual estimate)
- Delay risk %
- Budget risk %
- Confidence score %
- Recommended buffer (days)
- A factor-impact bar chart showing which inputs are pushing the estimate up
- A risk composition pie chart and a timeline comparison (your plan vs prediction vs industry benchmark)

## Limitations

- This is a rule-based estimator, not a trained model — it won't learn from real project outcomes on its own
- Industry and task baselines are illustrative reference values, not sourced from a specific dataset
- Useful for sanity-checking a plan and flagging risk factors early, not as a substitute for real project tracking data

## Project structure

```
├── app.py
├── requirements.txt
└── README.md
```
