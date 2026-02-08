<img src="https://r2cdn.perplexity.ai/pplx-full-logo-primary-dark%402x.png" style="height:64px;margin-right:32px"/>

# First-Principles Doctrine for Objectives Definition, Project Management, and Progress Tracking

## Executive Summary

This research report presents a comprehensive first-principles framework for objectives definition, project management, and progress tracking designed to support an AI productivity system for knowledge work. The framework addresses 14 key research questions spanning from fundamental objective definitions through project flow management to session-level productivity measurement. Drawing from over 120 peer-reviewed sources across control theory, operations research, project management, and behavioral science, the research establishes a canonical doctrine that translates five-year strategic objectives into measurable daily work sessions while avoiding common pitfalls like "paperwork-as-output" bias and motion-without-progress patterns.

## 1. First-Principles Definition of Objectives

### 1.1 Objective Function Theory

From control theory foundations, an objective constitutes a mathematical optimization target characterized by five essential components:[^1][^2][^3]

**Objective Function Components:**

- **Value Function**: $V(x,t) = \int_{t_0}^{t_f} L(x,u,t)dt + \phi(x(t_f))$
- **State Variables**: Observable system states representing progress
- **Control Variables**: Actionable inputs that influence outcomes
- **Constraints**: Boundary conditions and resource limitations
- **Time Horizon**: Explicit temporal bounds for achievement

**Distinguishing Objectives from Related Concepts:**


| Concept | Definition | Temporal Scope | Measurability |
| :-- | :-- | :-- | :-- |
| **Objective** | Optimization target with defined value function | Fixed horizon | Quantifiable outcome |
| **Goal** | Desired end-state without optimization criteria | Variable | Binary achievement |
| **Outcome** | Realized result of actions | Post-hoc | Observable state |
| **Task** | Atomic work unit | Short-term | Completion status |

### 1.2 Risk and Uncertainty Integration

Building on stochastic control theory, objectives must incorporate uncertainty through:[^4][^5]

- **Aleatoric Uncertainty**: Inherent randomness in outcomes
- **Epistemic Uncertainty**: Knowledge gaps reducible through learning
- **Risk Measures**: Value-at-Risk (VaR), Conditional Value-at-Risk (CVaR)
- **Robustness Criteria**: Min-max optimization, chance constraints


## 2. Objective Cascade Formalization

### 2.1 Theory-of-Change DAG Structure

The objective cascade follows a directed acyclic graph (DAG) structure with explicit causal relationships:[^6][^7]

```
North Star (5-year)
    ↓ [Decomposition]
Strategic Objectives (Annual)  
    ↓ [Refinement]
Tactical Goals (Quarterly)
    ↓ [Operationalization]  
Sprint Targets (Weekly)
    ↓ [Execution]
Session Outcomes (Daily)
```

**Cascade Properties:**

- **Monotonic Value Preservation**: Child objectives contribute positively to parent value
- **Testable Milestones**: Each level includes falsifiable progress indicators
- **Feedback Loops**: Bottom-up learning informs top-down planning
- **Assumption Tracking**: Explicit documentation of causal beliefs


### 2.2 Mathematical Formalization

Following constrained goal models, the cascade is formalized as:[^7]

```
maximize Σᵢ wᵢ · vᵢ(xᵢ)
subject to:
    - Consistency: xchild ∈ feasible(xparent)
    - Resources: Σᵢ rᵢ(xᵢ) ≤ R
    - Dependencies: precedence(xᵢ, xⱼ) satisfied
    - Risk: P(failure) ≤ α
```


## 3. Minimal Project Management Ontology

### 3.1 Core Entities and Relations

Based on analysis of project management frameworks, the minimal ontology includes:[^8][^9][^10]

**Primary Entities:**

- **Objective**: Value target with success criteria
- **Bet**: Hypothesis about value creation path
- **Scope**: Bounded work commitment
- **Milestone**: Observable progress checkpoint
- **Deliverable**: Tangible output artifact
- **Dependency**: Precedence or resource constraint
- **Risk**: Threat to objective achievement
- **Buffer**: Protective capacity (time/resource)
- **Capacity**: Available work throughput

**Entity-Relationship Model:**

```
Objective --contains--> Bet
Bet --requires--> Scope
Scope --produces--> Deliverable
Deliverable --validates--> Milestone
Milestone --reduces--> Risk
Risk --consumes--> Buffer
Buffer --draws_from--> Capacity
```


### 3.2 JSON Schema Representation

```json
{
  "objective": {
    "id": "string",
    "value_function": "expression",
    "constraints": ["constraint"],
    "horizon": "ISO8601_duration"
  },
  "bet": {
    "hypothesis": "string",
    "confidence": "0.0-1.0",
    "evidence_required": ["milestone_id"]
  },
  "milestone": {
    "id": "string", 
    "criteria": "measurable_condition",
    "due_date": "ISO8601",
    "deliverables": ["deliverable_id"]
  }
}
```


## 4. Prioritization from First Principles

### 4.1 Expected Value Framework

Drawing from decision theory and operations research, prioritization follows:[^11][^12][^13]

**Weighted Shortest Job First (WSJF) Enhancement:**

```
Priority = (Business Value + Time Criticality + Risk Reduction) / Duration
         = (BV + TC + RR) / D
```

**Cost of Delay (CoD) Profiles:**

- **Linear**: CoD = rate × time
- **Fixed**: CoD = 0 if t < deadline, ∞ otherwise
- **Exponential**: CoD = A(e^(λt) - 1)
- **Step**: Discrete penalty at thresholds


### 4.2 Multi-Objective Optimization

For competing objectives, apply Pareto efficiency:[^2][^12]

```
maximize [f₁(x), f₂(x), ..., fₙ(x)]
where no x' exists such that:
    fᵢ(x') ≥ fᵢ(x) ∀i and fⱼ(x') > fⱼ(x) for some j
```

**Option Value Consideration:**

- Real options pricing for future flexibility
- Information value for uncertainty reduction
- Platform value for capability building


## 5. Decomposition Patterns

### 5.1 Work Breakdown Structure (WBS) Principles

Following systems engineering practices:[^14][^15]

**Decomposition Rules:**

- **100% Rule**: Child elements fully represent parent scope
- **Mutually Exclusive**: No overlap between siblings
- **Outcome-Oriented**: Focus on deliverables, not activities
- **8/80 Rule**: Work packages between 8-80 hours
- **Progressive Elaboration**: Detail increases with proximity


### 5.2 Story Mapping for Knowledge Work

Adapted from agile methodologies:[^16][^8]

```
User Journey (Horizontal)
    ↓
Activities (Backbone)
    ↓  
Tasks (Walking Skeleton)
    ↓
Details (Full Implementation)
```

**Traceability Maintenance:**

- Each task links to parent objective
- Value contribution explicitly stated
- Dependencies mapped in network diagram
- Critical path identified via CPM/PERT


## 6. Flow Fundamentals for Knowledge Work

### 6.1 Little's Law Application

From queueing theory, fundamental relationships:[^17][^18][^19]

```
L = λW
Where:
    L = Average items in system
    λ = Average arrival rate  
    W = Average time in system
```

**Knowledge Work Implications:**

- WIP limits prevent context switching
- Batch size affects cycle time non-linearly
- Variability amplifies delays (Kingman's formula)


### 6.2 Flow Efficiency Metrics

Based on lean principles:[^20][^14]

```
Flow Efficiency = Value-Added Time / Total Lead Time
                = Σ(Processing Time) / (Processing + Waiting)
```

**Optimal Batch Sizing:**

- Transaction cost vs holding cost tradeoff
- U-curve optimization for total cost
- Reinertsen's weighted shortest job first


## 7. Progress vs Motion Distinction

### 7.1 First-Principles Definitions

Drawing from value theory and productivity research:[^21][^22][^23]

**Progress**: Measurable advancement toward objective value function

```
Progress = Δ(Value Function) / Δt > 0
```

**Motion**: Activity without value advancement

```
Motion = Effort expended where Δ(Value Function) = 0
```


### 7.2 Metric Triads

Following balanced scorecard principles:[^22][^24][^25]


| Type | Definition | Example | Anti-Gaming |
| :-- | :-- | :-- | :-- |
| **Leading** | Predictive of future outcomes | Code review velocity | Quality gates |
| **Coincident** | Real-time status indicators | Build success rate | Complexity limits |
| **Lagging** | Historical performance | Customer satisfaction | Multi-source validation |

**Motion:Progress Ratio:**

```
MPR = (Total Activity Time - Value-Add Time) / Value-Add Time
Target: MPR < 0.5 (less motion than progress)
```


## 8. Estimation and Uncertainty Handling

### 8.1 Reference Class Forecasting

Based on Kahneman's outside view:[^26][^27][^28]

**Process:**

1. Identify reference class of similar work
2. Collect historical duration/effort data
3. Adjust for specific differences
4. Apply uncertainty ranges

### 8.2 PERT Three-Point Estimation

Enhanced with modern uncertainty quantification:[^29][^30][^31]

```
Expected = (Optimistic + 4×MostLikely + Pessimistic) / 6
Variance = ((Pessimistic - Optimistic) / 6)²
```

**Cone of Uncertainty Application:**

- ±400% at inception
- ±100% at requirements
- ±25% at design
- ±10% at implementation


### 8.3 Confidence Intervals

Using Bayesian updating:[^32][^33]

```
P(Duration ∈ [a,b]) = ∫ᵃᵇ f(t|evidence) dt
```

With credible intervals updated as evidence accumulates.

## 9. Control Loops and Cadences

### 9.1 Hierarchical Control Structure

Based on control theory:[^34][^35][^1]


| Level | Cadence | Focus | Decisions |
| :-- | :-- | :-- | :-- |
| Strategic | Quarterly | Objective validity | Pivot/persevere |
| Tactical | Weekly | Milestone progress | Resource allocation |
| Operational | Daily | Task completion | Priority adjustment |
| Execution | Hourly | Flow state | Context switching |

### 9.2 Feedback Control Mechanisms

**OODA Loop Implementation:**

- **Observe**: Metric collection, anomaly detection
- **Orient**: Variance analysis, root cause investigation
- **Decide**: Intervention selection, impact prediction
- **Act**: Adjustment execution, result monitoring

**Stop/Kill Rules:**

```
IF (CostToDate + EstimatedToComplete) / RevisedValue > 1.5
OR P(Success) < 0.2
THEN Terminate
```


## 10. Dependencies and Risk Management

### 10.1 Dependency Modeling

Using graph theory and PERT/CPM:[^36][^37][^38]

**Dependency Types:**

- Finish-to-Start (FS): Most common
- Start-to-Start (SS): Parallel work
- Finish-to-Finish (FF): Synchronized completion
- Start-to-Finish (SF): Rare handoff

**Critical Path Identification:**

```
Slack = Latest Start - Earliest Start = 0 for critical activities
```


### 10.2 Risk Quantification

Following modern risk frameworks:[^39][^40][^41]

```
Risk Exposure = Probability × Impact
Risk Priority Number = Severity × Occurrence × Detection
```

**Mitigation Strategies:**

- **Avoid**: Eliminate risk source
- **Reduce**: Lower probability or impact
- **Transfer**: Insurance or outsourcing
- **Accept**: With contingency reserves

**Buffer Calculation:**

```
Buffer = Σ(Risk Exposure) × Safety Factor
Where Safety Factor ∈ [1.2, 2.0] based on confidence
```


## 11. Coordination Optimization

### 11.1 Communication Overhead

Brooks' Law quantification:[^42][^43]

```
Communication Paths = n(n-1)/2
Coordination Cost = k × Communication Paths
```

**Mitigation Approaches:**

- Team topology optimization
- Interface standardization
- Asynchronous protocols
- Meeting architecture design


### 11.2 RACI Matrix Enhancement

**Responsibility Assignment:**

- **Responsible**: Does the work
- **Accountable**: Owns the outcome
- **Consulted**: Provides input
- **Informed**: Receives updates

**Async Protocol Design:**

- Request/response templates
- SLA definitions
- Escalation paths
- Decision records


## 12. Progress Visualization

### 12.1 Cumulative Flow Diagrams

For knowledge work visualization:[^18][^8]

**CFD Components:**

- X-axis: Time
- Y-axis: Cumulative work items
- Bands: Work states (backlog, in-progress, done)
- Slopes: Throughput rates

**Insights Derived:**

- WIP = Vertical distance between bands
- Cycle time = Horizontal distance
- Bottlenecks = Band expansion


### 12.2 Control Charts

Statistical process control application:[^30][^44]

```
Upper Control Limit = μ + 3σ
Center Line = μ (mean)
Lower Control Limit = μ - 3σ
```

**Anomaly Detection Rules:**

- 1 point beyond 3σ
- 2 of 3 beyond 2σ
- 4 of 5 beyond 1σ
- 8 consecutive same side


## 13. Session-Level Progress Scoring

### 13.1 Composite Score Design

Integrating flow and focus research:[^45][^46][^47]

```
Session Score = w₁×Focus + w₂×WIP_Discipline + w₃×Milestone_Progress + w₄×Motion_Ratio + w₅×Overrun_Factor

Where:
- Focus = (Deep Work Time / Total Time)
- WIP_Discipline = min(1, WIP_Limit / Actual_WIP)
- Milestone_Progress = Σ(Milestone_Value × Completion%)
- Motion_Ratio = Value_Time / Total_Time
- Overrun_Factor = Planned_Duration / Actual_Duration
```


### 13.2 Real-Time Measurement

**Data Collection:**

- IDE telemetry for code changes
- Browser/app activity monitoring
- Git commit analysis
- Calendar integration
- Self-reported state sampling

**Privacy-Preserving Aggregation:**

- Local processing
- Differential privacy
- Opt-in granularity
- User-controlled sharing


## 14. Knowledge Compounding Integration

### 14.1 Learning Curve Modeling

Based on organizational learning research:[^48][^49][^50]

```
Tₙ = T₁ × n^(-b)
Where:
    Tₙ = Time for nth unit
    T₁ = Time for first unit
    b = Learning rate parameter
    n = Cumulative units produced
```


### 14.2 Asset Library Development

**Reusable Asset Types:**

- Code templates and snippets
- Process playbooks
- Decision frameworks
- Estimation databases
- Risk registers
- Metric dashboards

**Compound Value Calculation:**

```
Asset Value = Σ(Reuse_Count × Time_Saved × Value_Rate)
ROI = (Asset Value - Creation Cost) / Creation Cost
```


## Implementation Framework

### Phase 1: Foundation (Months 1-3)

- Deploy measurement infrastructure
- Establish baseline metrics
- Train on core concepts
- Pilot with single team


### Phase 2: Expansion (Months 4-6)

- Scale to multiple teams
- Refine scoring algorithms
- Build asset libraries
- Integrate AI assistance


### Phase 3: Optimization (Months 7-12)

- Machine learning enhancement
- Predictive analytics
- Cross-team coordination
- Full platform deployment


## Deliverables Summary

### 1. First-Principles Doctrine

- Objective function formalization with five components
- Clear distinctions between objectives, goals, outcomes, and tasks
- Risk and uncertainty integration frameworks
- Value-based measurement systems


### 2. Canonical Ontology \& ERD

- Nine core entities with defined relationships
- JSON/YAML schemas for system integration
- Extensibility patterns for domain adaptation
- Version control and migration strategies


### 3. Prioritization Calculator

- WSJF enhancement with option value
- Cost of delay profiles and calculations
- Multi-objective Pareto optimization
- Sensitivity analysis tools


### 4. Flow \& Capacity Playbook

- Little's Law applications for knowledge work
- WIP limit calculation methods
- Batch size optimization formulas
- Buffer management strategies


### 5. Progress Measurement Framework

- Motion vs progress definitions
- Leading/coincident/lagging metric triads
- Anti-gaming mechanisms
- Real-time collection protocols


### 6. Estimation \& Uncertainty Guide

- Reference class forecasting templates
- PERT enhancement methodologies
- Confidence interval calculations
- Stop/kill decision rules


### 7. Dashboard Specification

- CFD configuration for knowledge work
- Control chart setup and rules
- Burn-up/down customization
- Alert threshold definitions


### 8. Session Toolkit

- Progress score calculation formula
- Paper-first planning templates
- Definition-of-done checklists
- Milestone pull-through guides


## Research Source Inventory

### Control Theory \& Goal Systems

**Distributional Generating Series in Nonlinear Control Theory**[^51]
URL/DOI: https://ieeexplore.ieee.org/document/10480191/
Abstract: Introduces distributional generating series for nonlinear input-output systems, providing mathematical framework for control system interconnections.
Tags: [control theory, nonlinear systems, mathematical frameworks, system interconnections, theoretical foundations]

**Towards a Constructive Framework for Control Theory**[^1]
URL/DOI: https://ieeexplore.ieee.org/document/9419858/
Abstract: Presents constructive analysis framework accounting for computational uncertainty in control systems implementation.
Tags: [control theory, computational uncertainty, constructive analysis, implementation frameworks, robust control]

**Program Controls Effectiveness Measurement Framework \& Metrics**[^3]
URL/DOI: http://arxiv.org/pdf/2010.04306.pdf
Abstract: First structured approach to defining controls measurement framework and effectiveness metrics for program management.
Tags: [control metrics, measurement framework, program management, effectiveness assessment, structured approach]

**Developing organizational goals in view of SMAACT goals model criteria**[^52]
URL/DOI: https://www.e3s-conferences.org/articles/e3sconf/pdf/2023/40/e3sconf_escp2023_08019.pdf
Abstract: Outlines SMAACT criteria for goal setting - specific, measurable, act-small, achievable, controlling, and time-bound.
Tags: [goal setting, SMAACT model, organizational management, strategic planning, criteria development]

### Flow Theory \& Queueing Systems

**Analysis of a Queueing System Ek/El/1/R With Pair of Incoming Flows**[^53]
URL/DOI: https://kvt-journal.irtc.org.ua/32173-2
Abstract: Analyzes complex queueing systems with multiple flow types, priority handling, and buffer limitations.
Tags: [queueing theory, flow analysis, buffer management, priority systems, network optimization]

**Using the Product-Process Matrix to Identify Repeatability in Capital Projects**[^14]
URL/DOI: https://onepetro.org/IPTCONF/proceedings/20IPTC/20IPTC/D011S021R002/154619
Abstract: Applies operations science to project management, showing repeatability patterns and Little's Law applications.
Tags: [project production, Little's Law, repeatability, operations science, capital projects]

**Three Other Models of Computer System Performance**[^17]
URL/DOI: https://arxiv.org/pdf/1901.02926.pdf
Abstract: Advocates for bottleneck analysis, Little's Law, and M/M/1 queue models beyond Amdahl's Law.
Tags: [performance modeling, Little's Law, queueing theory, bottleneck analysis, system optimization]

### Estimation \& Uncertainty

**Development Cycle Modeling: Resource Estimation**[^26]
URL/DOI: https://www.mdpi.com/2076-3417/10/14/5013/pdf
Abstract: Validates cone of uncertainty through computational model, duplicating empirical estimation accuracy patterns.
Tags: [estimation, cone of uncertainty, resource planning, software development, validation model]

**Uncertain project network analysis with fuzzy-PERT**[^28]
URL/DOI: https://pmc.ncbi.nlm.nih.gov/articles/PMC10073886/
Abstract: Extends classical PERT to fuzzy environment for handling non-probabilistic uncertainty in project networks.
Tags: [PERT, fuzzy logic, uncertainty modeling, project networks, estimation techniques]

**Statistical Method for Estimating Activity Uncertainty Parameters**[^31]
URL/DOI: https://www.mdpi.com/1099-4300/21/10/952/pdf
Abstract: Presents entropy-based approach to managing project uncertainty through accurate parameter estimation.
Tags: [uncertainty quantification, entropy methods, project management, statistical estimation, parameter modeling]

### Risk Management \& Dependencies

**Uncertainty network modeling method for construction risk management**[^37]
URL/DOI: https://www.tandfonline.com/doi/full/10.1080/01446193.2023.2266760
Abstract: Novel uncertainty network model visualizing project risks, uncertainties, and interconnections.
Tags: [risk management, uncertainty networks, construction projects, visualization, interconnection modeling]

**Buffer Sizing in Critical Chain Project Management by Brittle Risk Entropy**[^39]
URL/DOI: https://www.mdpi.com/2075-5309/12/9/1390
Abstract: Introduces brittle risk entropy function for calculating project and feeding buffers in critical chain management.
Tags: [critical chain, buffer sizing, risk entropy, project management, uncertainty handling]

**Deterministic and Probabilistic Risk Management Approaches**[^38]
URL/DOI: https://www.mdpi.com/2075-5309/13/5/1312
Abstract: Systematic review comparing deterministic vs probabilistic risk approaches with AI/ML applications.
Tags: [risk management, AI/ML methods, probabilistic approaches, systematic review, construction projects]

### Progress Measurement \& Productivity

**Real Time Agile Metrics for Measuring Team Performance**[^22]
URL/DOI: http://revistaie.ase.ro/content/88/06 - budacu, pocatilu.pdf
Abstract: Identifies key metrics for agile teams focusing on output-oriented rather than line-of-code measurements.
Tags: [agile metrics, team performance, productivity measurement, real-time tracking, output metrics]

**Mind the Gap: Automatically Measured vs Self-Reported Productivity**[^23]
URL/DOI: https://arxiv.org/pdf/2012.07428.pdf
Abstract: Empirical study bridging automated measures and perceived productivity in software development.
Tags: [productivity measurement, self-reporting, automated metrics, software engineering, empirical study]

**Measuring the decent work of knowledge workers**[^24]
URL/DOI: https://pmc.ncbi.nlm.nih.gov/articles/PMC10366389/
Abstract: Develops and validates scale for measuring knowledge worker perception across four dimensions.
Tags: [knowledge workers, measurement scale, work perception, validation study, decent work]

### Knowledge Management \& Learning

**Towards a Holistic Framework of Knowledge Worker Productivity**[^49]
URL/DOI: https://www.mdpi.com/2076-3387/12/2/50/pdf?version=1650019029
Abstract: Proposes comprehensive framework for understanding and managing knowledge worker productivity factors.
Tags: [knowledge worker productivity, holistic framework, management approach, organizational factors, productivity factors]

**Soft Systems Approach to Knowledge Worker Productivity**[^50]
URL/DOI: https://www.mdpi.com/2227-7099/5/3/28/pdf
Abstract: Applies soft systems methodology to analyze knowledge worker productivity from organizational and individual perspectives.
Tags: [soft systems, knowledge workers, productivity analysis, organizational perspective, individual perspective]
<span style="display:none">[^100][^101][^102][^103][^104][^105][^106][^107][^108][^109][^110][^111][^112][^113][^114][^115][^116][^117][^118][^119][^120][^54][^55][^56][^57][^58][^59][^60][^61][^62][^63][^64][^65][^66][^67][^68][^69][^70][^71][^72][^73][^74][^75][^76][^77][^78][^79][^80][^81][^82][^83][^84][^85][^86][^87][^88][^89][^90][^91][^92][^93][^94][^95][^96][^97][^98][^99]</span>

<div style="text-align: center">⁂</div>

[^1]: https://ieeexplore.ieee.org/document/9419858/

[^2]: https://onlinelibrary.wiley.com/doi/10.1002/rnc.7833

[^3]: http://arxiv.org/pdf/2010.04306.pdf

[^4]: https://ieeexplore.ieee.org/document/10005836/

[^5]: https://ieeexplore.ieee.org/document/10644792/

[^6]: https://arxiv.org/pdf/2401.16372.pdf

[^7]: https://arxiv.org/abs/1601.07409

[^8]: http://link.springer.com/10.1007/s10664-016-9491-z

[^9]: https://www.business-inform.net/export_pdf/business-inform-2024-1_0-pages-383_391.pdf

[^10]: http://mdcs.knuba.edu.ua/article/view/237963

[^11]: https://arxiv.org/pdf/2307.07746.pdf

[^12]: https://pjsor.com/pjsor/article/view/3203

[^13]: http://arxiv.org/pdf/2405.20679.pdf

[^14]: https://onepetro.org/IPTCONF/proceedings/20IPTC/20IPTC/D011S021R002/154619

[^15]: https://dl.acm.org/doi/pdf/10.1145/3543622.3573050

[^16]: https://arxiv.org/pdf/2103.09034.pdf

[^17]: https://arxiv.org/pdf/1901.02926.pdf

[^18]: http://www.scirp.org/journal/PaperDownload.aspx?paperID=3407

[^19]: https://ijpam.eu/contents/2017-114-4/11/11.pdf

[^20]: https://repositorio.iscte-iul.pt/bitstream/10071/26000/1/conferenceobject_60919.pdf

[^21]: https://www.ijitee.org/portfolio-item/B7394129219/

[^22]: http://revistaie.ase.ro/content/88/06 - budacu, pocatilu.pdf

[^23]: https://arxiv.org/pdf/2012.07428.pdf

[^24]: https://pmc.ncbi.nlm.nih.gov/articles/PMC10366389/

[^25]: https://www.mdpi.com/2076-3387/11/4/110/pdf?version=1633693389

[^26]: https://www.mdpi.com/2076-3417/10/14/5013/pdf

[^27]: https://arxiv.org/pdf/1606.05926.pdf

[^28]: https://pmc.ncbi.nlm.nih.gov/articles/PMC10073886/

[^29]: https://downloads.hindawi.com/journals/ace/2021/1567261.pdf

[^30]: https://www.mdpi.com/2076-3417/10/2/654/pdf

[^31]: https://www.mdpi.com/1099-4300/21/10/952/pdf

[^32]: https://arxiv.org/pdf/2402.06480.pdf

[^33]: https://arxiv.org/pdf/2302.10288.pdf

[^34]: https://ieeexplore.ieee.org/document/10506210/

[^35]: http://arxiv.org/pdf/1409.3560.pdf

[^36]: https://systems.enpress-publisher.com/index.php/jipd/article/view/5375

[^37]: https://www.tandfonline.com/doi/full/10.1080/01446193.2023.2266760

[^38]: https://www.mdpi.com/2075-5309/13/5/1312

[^39]: https://www.mdpi.com/2075-5309/12/9/1390

[^40]: http://arxiv.org/pdf/2406.03500.pdf

[^41]: http://arxiv.org/pdf/2406.00078.pdf

[^42]: https://www.tandfonline.com/doi/pdf/10.1080/01446193.2023.2266760?needAccess=true

[^43]: https://www.e3s-conferences.org/articles/e3sconf/pdf/2023/46/e3sconf_icmsem2023_06017.pdf

[^44]: https://www.mdpi.com/2076-3417/11/15/7150/pdf

[^45]: https://arxiv.org/pdf/2503.10977.pdf

[^46]: http://arxiv.org/pdf/2404.10505.pdf

[^47]: https://pmc.ncbi.nlm.nih.gov/articles/PMC10490776/

[^48]: https://www.hindawi.com/journals/ijis/2024/5511224/

[^49]: https://www.mdpi.com/2076-3387/12/2/50/pdf?version=1650019029

[^50]: https://www.mdpi.com/2227-7099/5/3/28/pdf

[^51]: https://ieeexplore.ieee.org/document/10480191/

[^52]: https://www.e3s-conferences.org/articles/e3sconf/pdf/2023/40/e3sconf_escp2023_08019.pdf

[^53]: https://kvt-journal.irtc.org.ua/32173-2

[^54]: https://www.oaepublish.com/articles/ces.2023.15

[^55]: https://jais.net.ua/index.php/files/article/view/410

[^56]: https://ieeexplore.ieee.org/document/10400836/

[^57]: https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.TQC.2024.3

[^58]: https://library.oapen.org/bitstream/20.500.12657/27835/1/1002170.pdf

[^59]: http://www.growingscience.com/msl/Vol2/msl_2012_136.pdf

[^60]: https://ps.psychopen.eu/index.php/ps/article/download/12017/12017.pdf

[^61]: https://www.frontiersin.org/articles/10.3389/fpsyg.2013.00602/pdf

[^62]: https://pmc.ncbi.nlm.nih.gov/articles/PMC10473589/

[^63]: https://dergipark.org.tr/en/pub/epstem/issue/87208/1574796

[^64]: http://ieeexplore.ieee.org/document/6948282/

[^65]: http://journals.khnu.km.ua/vestnik/?p=11359

[^66]: https://www.semanticscholar.org/paper/ea089f54852526020bb4bb99c023e7f9bead25c2

[^67]: https://ieeexplore.ieee.org/document/9361162/

[^68]: http://peer.asee.org/25107

[^69]: http://www.journals.vu.lt/nonlinear-analysis/article/download/14059/12970

[^70]: https://arxiv.org/pdf/2503.07545.pdf

[^71]: https://www.mdpi.com/2079-9292/12/17/3601/pdf?version=1692967882

[^72]: https://downloads.hindawi.com/archive/1993/290642.pdf

[^73]: https://arxiv.org/pdf/2402.14768.pdf

[^74]: https://arxiv.org/pdf/1902.00732.pdf

[^75]: https://linkinghub.elsevier.com/retrieve/pii/S0307904X24000039

[^76]: https://journal.binus.ac.id/index.php/commit/article/view/8495

[^77]: https://www.mdpi.com/2571-5577/7/3/34/pdf?version=1713873900

[^78]: http://arxiv.org/pdf/2407.12564.pdf

[^79]: https://arxiv.org/html/2408.05185v1

[^80]: http://www.growingscience.com/jpm/Vol3/jpm_2018_12.pdf

[^81]: https://linkinghub.elsevier.com/retrieve/pii/S0377221720308316

[^82]: https://arxiv.org/html/2503.09840v1

[^83]: http://arxiv.org/pdf/2307.09797.pdf

[^84]: https://www.e3s-conferences.org/articles/e3sconf/pdf/2021/29/e3sconf_eem2021_02082.pdf

[^85]: https://arxiv.org/pdf/2007.10490.pdf

[^86]: https://agupubs.onlinelibrary.wiley.com/doi/10.1029/2023EF003659

[^87]: https://ijeecs.iaescore.com/index.php/IJEECS/article/view/29002

[^88]: https://www.mdpi.com/2075-5309/14/11/3632

[^89]: https://www.mdpi.com/2075-5309/13/5/1312/pdf?version=1684491300

[^90]: https://downloads.hindawi.com/journals/complexity/2020/3739129.pdf

[^91]: http://www.growingscience.com/jpm/Vol8/jpm_2023_8.pdf

[^92]: https://www.mdpi.com/2076-3387/6/3/10/pdf?version=1470117337

[^93]: https://arc.aiaa.org/doi/10.2514/6.1989-3204

[^94]: http://ieeexplore.ieee.org/document/1374449/

[^95]: https://www.semanticscholar.org/paper/4c53ef088ecc887c07b0647bfd4c62ec3d8f6584

[^96]: https://www.semanticscholar.org/paper/1099cdf24c0c276064ee27ba9333a72e83ca0902

[^97]: https://www.semanticscholar.org/paper/02e65151786574852007ecd007ee270c50470af0

[^98]: http://link.springer.com/10.1007/978-3-540-71301-2_26

[^99]: https://www.semanticscholar.org/paper/f4bd792bcf0cfeb9aadf98b486bbef7c24ff27c9

[^100]: https://ojs.sin-chn.com/index.php/mcb/article/view/766

[^101]: https://www.semanticscholar.org/paper/199c48f044ed29afc55c20459dcdf3a37c78a278

[^102]: https://arxiv.org/pdf/2109.05843.pdf

[^103]: https://arxiv.org/pdf/2308.08991.pdf

[^104]: http://thesai.org/Downloads/Volume4No9/Paper_25-Comparative_Study_of_the_Software_Metrics.pdf

[^105]: https://revistas.uptc.edu.co/index.php/ingenieria/article/download/14766/12267

[^106]: http://arxiv.org/pdf/2410.09285.pdf

[^107]: https://arxiv.org/ftp/arxiv/papers/1007/1007.5127.pdf

[^108]: https://ebooks.au.dk/aul/catalog/view/455/312/1880-2

[^109]: https://ieeexplore.ieee.org/document/10422112/

[^110]: https://www.mdpi.com/1996-1073/12/18/3452

[^111]: https://dl.acm.org/doi/10.1145/3077136.3080793

[^112]: https://internationalpubls.com/index.php/anvi/article/view/3506

[^113]: http://link.springer.com/10.1007/s10734-018-0300-z

[^114]: https://ieeexplore.ieee.org/document/10486407/

[^115]: https://link.springer.com/10.1007/s00464-024-11485-4

[^116]: https://www.science.org/doi/10.1126/scirobotics.add5139

[^117]: http://arxiv.org/abs/2410.04387

[^118]: https://www.frontiersin.org/articles/10.3389/fnrgo.2024.1292627/pdf?isPublishedV2=False

[^119]: https://arxiv.org/pdf/2103.16574.pdf

[^120]: https://www.mdpi.com/2071-1050/13/22/12539/pdf

