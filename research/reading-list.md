# Implicit VIO research landscape

_Updated 2026-12-12._ Research landscape for implicit VIO in representation space (RGB + depth + IMU), continuing SkyJEPA and AvoidJEPA. Single source of truth for the reading list, the knowledge graph, weekly updates and daily readings.

- Interactive knowledge graph: [knowledge_graph.html](knowledge_graph.html) (open locally in a browser; also published as a claude.ai artifact).
- Data: [data/landscape.json](data/landscape.json). Edit that file, then run `python3 scripts/build_research.py` to rebuild this page and the graph.

Status: **checked**: Abstract or paper page read on 2026-12-12; summary reflects it.; **listed**: Found in a search on 2026-12-12; title and venue confirmed, abstract not yet read. Read before citing.; **known**: Established paper from prior knowledge; identifiers believed correct, spot-check before citing.

Tier: **core**: Read first. Directly shapes the method or is the closest prior work.; **key**: Important context or a likely baseline.; **background**: Foundations and wider field; skim or read when needed.

## Core reading order

1. [A Path Towards Autonomous Machine Intelligence](https://openreview.net/forum?id=BZ5a1r-kVsf) (LeCun, 2022, OpenReview position paper). Advisor's #1. Defines JEPA, energy-based world models, and the hierarchical world model + cost + planner architecture this project instantiates. Read for the 'what should the latent keep or reject' framing.
2. [SkyJEPA: Learning Long-Horizon World Models for Zero-Shot Sim-to-Real Control of Quadrotors](https://arxiv.org/abs/2606.23444) (Rao, Zhang, Balestriero, LeCun, Loianno, 2026, arXiv 2606.23444). Advisor's #2 and the project's parent. The project's parent. JEPA latent dynamics for quadrotors, a physics-inspired prober from frozen latents to physical state, sampling-based control on embedded hardware, zero-shot sim-to-real. Code: github.com/arplaboratory/SkyJEPA. Depends on external state estimates, which this project aims to remove.
3. [LeWorldModel: Stable End-to-End Joint-Embedding Predictive Architecture from Pixels](https://arxiv.org/abs/2603.19312) (Maes, Le Lidec, Scieur, LeCun, Balestriero, 2026, NeurIPS 2026, arXiv 2603.19312). Advisor's #3. End-to-end JEPA from pixels with only a next-embedding MSE loss and SIGReg (pushes latents toward an isotropic Gaussian; no EMA or stop-grad). ~15M params (ViT-Tiny encoder, AdaLN action-conditioned predictor), one GPU, CEM planning ~48x faster than DINO-WM. Directly answers the advisor's question on what distribution the latent should assume. The encoder J-LAW freezes.
4. [H-JEPA: End-to-End Learning of Hierarchical World Models for Visual Planning](https://arxiv.org/abs/2610.06805) (Zhang, Terver, Rabbat, LeCun, Balestriero, 2026, arXiv 2610.06805). Advisor's #4. A stack of action-conditioned JEPAs trained end-to-end, each level predicting further ahead at a coarser time stride; higher-level predictions become subgoals for the level below. Beats flat LeWM at lower planning compute (Visual AntMaze 18% to 73% with three levels); adds an inverse-dynamics loss. Template for combining local reactive and global navigation.
5. [What Drives Success in Physical Planning with Joint-Embedding Predictive World Models?](https://arxiv.org/abs/2512.24497) (Terver, Yang, Ponce, Bardes, LeCun, 2025, arXiv 2512.24497). Advisor's #5. Systematic ablation of JEPA-WM design choices (architecture, objective, planner) on navigation and manipulation; beats DINO-WM and V-JEPA-2-AC. Use as the design checklist. Code, data and checkpoints released.
6. [LeJEPA: Provable and Scalable Self-Supervised Learning Without the Heuristics](https://arxiv.org/abs/2511.08544) (Balestriero, LeCun, 2025, arXiv 2511.08544). Isotropic-Gaussian embedding regularizer (SIGReg) that removes stop-grad/EMA heuristics. Co-author overlap with SkyJEPA; likely the training objective to start from.
7. [Learning from Reward-Free Offline Data: A Case for Planning with Latent Dynamics Models (PLDM)](https://arxiv.org/abs/2502.14819) (Sobal, Zhang, Ji, Cho, LeCun et al., 2025, NeurIPS 2025, arXiv 2502.14819). JEPA latent dynamics trained on reward-free offline navigation data generalizes better than offline RL. Shares SkyJEPA's second author; the closest methodological template for offline-collected GenesisSim trajectories.
8. [DINO-WM: World Models on Pre-trained Visual Features enable Zero-shot Planning](https://arxiv.org/abs/2411.04983) (Zhou, Pan, LeCun, Pinto, 2025, ICML 2025). Frozen DINOv2 patch features + ViT predictor + CEM planning. The standard baseline for JEPA-style world models; also the frozen-encoder option for this project.
9. [V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning](https://arxiv.org/abs/2506.09985) (Assran et al., 2025, arXiv 2506.09985). Scaled video JEPA plus an action-conditioned post-trained predictor (V-JEPA 2-AC) used for zero-shot robot planning with CEM. Reference recipe for the predictor.
10. [SeeSE3: Emergence of 3D Space in Vision Features](https://arxiv.org/abs/2607.14228) (Chen, Ebrahimi, Kitashov, Yang, Guibas, Pătrăucean, Ovsjanikov, 2026, arXiv 2607.14228). Self-supervised vision models have latent subspaces where feature differences track relative camera motion (SE(3)) via a light adapter. Strongest evidence for the project's hypothesis; its probes are a ready evaluation protocol.
11. [What Can Latent World Models Know? Physical Information in Multimodal Predictive Representations](https://arxiv.org/abs/2607.27017) (Tan et al., 2026, arXiv 2607.27017). Action-conditioned multimodal JEPAs: a quantity becomes linearly decodable when its modality is a prediction target, not merely an input; longer horizons improve position and velocity readout. Direct design guidance for the fuser and for whether to predict IMU.
12. [Automated Construction of Cognitive Maps with Visual Predictive Coding](https://arxiv.org/abs/2308.10913) (Gornet, Thomson, 2024, Nature Machine Intelligence 2024). A next-frame predictive model in Minecraft builds latent codes from which position is decodable, without pose labels. The most direct evidence that prediction alone yields localization.
13. [J-LAW: Joint Localization and Action-Conditioned World Modeling via Coupled Latent Factor Graphs](https://arxiv.org/abs/2606.28712) (Cao, Chen, 2026, arXiv 2606.28712). Closest prior work to the starting experiment: metric poses, JEPA latents (frozen LeWM) and persistent latent landmarks in one factor graph with latent loop closures. Leaves full metric localization gains and closed-loop planning as future work, which is the project's opening.
14. [LatentSLAM: Unsupervised Multi-Sensor Representation Learning for Localization and Mapping](https://scholar.google.com/scholar?q=LatentSLAM+Unsupervised+Multi-Sensor+Representation+Learning+for+Localization+and+Mapping) (Çatal, Jansen, Verbelen, Dhoedt, Dambre, 2021, ICRA 2021). Generative latent state from camera, lidar and radar used as nodes in a topological map for localization. The closest older precedent to 'fused latent as state estimator'.
15. [DeepVIO: Self-supervised Deep Learning of Monocular Visual Inertial Odometry using 3D Geometric Constraints](https://arxiv.org/abs/1906.11435) (Han et al., 2019, IROS 2019). Named in the Dec 11 plan as the related prior work. Self-supervised learned VIO from stereo geometric constraints; fuses optical-flow and IMU features.
16. [Selective Sensor Fusion for Neural Visual-Inertial Odometry](https://arxiv.org/abs/1903.01534) (Chen et al., 2019, CVPR 2019). Soft/hard attention masks decide how much to trust each modality per step; robust to blur, occlusion and IMU degradation. The cleanest template for a learned fuser.
17. [AquaJEPA: Action-Conditioned Multimodal Predictive Representations for Underwater Robot Dynamics](https://arxiv.org/abs/2607.29393) (Gazzaev, Gavrilov, Muravyov, 2026, arXiv 2607.29393). Multimodal action-conditioned JEPA (RGB, sonar, proprioception) with explicit sensor-validity masks, feeding a receding-horizon planner; evaluated under DVL dropout. The nearest architecture to 'encoder per modality + fuser + planner' outside aerial robots.
18. [Latent World Models with Monotone Planning Costs for Image-Goal Navigation](https://arxiv.org/abs/2608.09073) (Chahe, Cai, Zhou, 2026, arXiv 2608.09073). Shows latent cosine costs can be mis-ordered and mislead CEM; adds a monotone cost-ranking loss. Beats NWM and DINO-WM. Evidence for the 'noisy latent is a bad cost' observation from the Dec 11 plan.
19. [MAD: Mapping-Aware World Models for Agile Quadrotor Flight](https://arxiv.org/abs/2606.04534) (Zhang et al., 2026, arXiv 2606.04534). Dreamer-style world model that reconstructs robocentric occupancy/visibility grids from RealSense D435i depth; 5 m/s real forest flight. Still uses VIO at deployment: a direct comparison point for removing it.
20. AvoidJEPA (lab work in progress) (Lab-internal, 2026, not public). Obstacle avoidance via future depth prediction on top of SkyJEPA. No public paper found on 2026-12-12; still relies on classical state estimation, which stage 1 of this project removes. Add the paper or repo link here once available.

## Advisor's guiding questions

- **How can world models help aerial navigation, locally and globally?** Advisor question 1. Local reactive: SkyJEPA, AvoidJEPA, MAD, Flying on Imagination (obstacle avoidance by predicting depth/occupancy). Global: H-JEPA subgoals, NWM and monotone-cost planning for goal images, GLaM memory for exploration, policy-guided planning for instructions.
- **What distribution should the egocentric latent assume, and what should it keep or reject?** Advisor question 2. LeJEPA/LeWM argue for an isotropic Gaussian (SIGReg) to maximize information; VICReg for variance/covariance. Keep: ego-motion, geometry, free space (SeeSE3, POKEWORLD: keep what you predict). Reject: texture and lighting nuisances. Watch for action-insensitive encoders (Keeping JEPA WMs Plannable).
- **How to collect training data: simulation, real, or pretrained encoders?** Advisor question 3. SkyJEPA and MAD train fully in randomized simulation; PLDM shows reward-free offline data suffices; DINO-WM, V-JEPA 2 and AnyLoc show frozen pretrained encoders cut real-data needs. GenesisSim with a simulated RealSense is the planned source.
- **How can localization information be injected into the representation?** Advisor question 4, the most relevant to Gard. Options in the literature: pose/IMU as prediction targets (POKEWORLD), inverse-dynamics losses (H-JEPA, Keeping Plannable), physics probers (SkyJEPA), equivariance to ego-motion (seq-JEPA, SeeSE3), latent landmarks and loop closures (J-LAW, LatentSLAM), and scene-specific heads (ACE, PoseNet).

## Open questions the project can own

- **Is metric pose decodable from fused RGB+depth+IMU JEPA latents?** (Geometry inside learned representations, JEPA and predictive representation learning, Learned VO, VIO and inertial odometry). SkyJEPA's prober recovers dynamics state; SeeSE3 and the POKEWORLD study show targets and horizons decide what is decodable. Nobody has reported position/orientation drift of a JEPA prober against learned VIO on the same flights.
- **Landmark recall for relocalization inside a world model** (Place recognition and relocalization, Implicit maps and cognitive maps, Latent world models and planning). J-LAW couples latent landmarks with metric poses in a factor graph but leaves metric localization and closed-loop planning as future work. Retrieval methods (MegaLoc, AnyLoc) are not predictive. This is the gap named in the Dec 11 plan.
- **IMU as action, observation, or prediction target** (Multimodal sensor fusion, Learned VO, VIO and inertial odometry, Latent world models and planning). Learned VIO treats IMU as an observation; JEPA world models condition on actions. The POKEWORLD result suggests a modality becomes decodable only when it is also a prediction target, which argues for predicting IMU too.
- **Planning cost: prober metric state vs latent distance** (Sampling-based MPC and safety in latent space, Latent world models and planning, Goal-image and language navigation). Noisy latents make latent-distance costs non-monotone (Chahe et al. 2026). SkyJEPA plans on probed physical state. The project's choice of a metric-space planner fits this evidence.
- **Robustness of learned features under agile motion** (Learned VO, VIO and inertial odometry, Learned quadrotor flight and aerial world models). The plan hypothesises learned features beat handcrafted ones under motion blur at speed. Few learned VIO papers test aggressive quadrotor flight; Cioffi et al. and AirIO are the closest evidence.

## Reading list by area

### JEPA and predictive representation learning

Self-supervised learning that predicts in embedding space instead of pixels. The representation family the project builds on.

| Paper | Year | Venue | Tier | Status | Why it matters |
|---|---|---|---|---|---|
| [LeWorldModel: Stable End-to-End Joint-Embedding Predictive Architecture from Pixels](https://arxiv.org/abs/2603.19312) | 2026 | NeurIPS 2026, arXiv 2603.19312 | core | checked | Advisor's #3. End-to-end JEPA from pixels with only a next-embedding MSE loss and SIGReg (pushes latents toward an isotropic Gaussian; no EMA or stop-grad). ~15M params (ViT-Tiny encoder, AdaLN action-conditioned predictor), one GPU, CEM planning ~48x faster than DINO-WM. Directly answers the advisor's question on what distribution the latent should assume. The encoder J-LAW freezes. |
| [V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning](https://arxiv.org/abs/2506.09985) | 2025 | arXiv 2506.09985 | core | listed | Scaled video JEPA plus an action-conditioned post-trained predictor (V-JEPA 2-AC) used for zero-shot robot planning with CEM. Reference recipe for the predictor. |
| [LeJEPA: Provable and Scalable Self-Supervised Learning Without the Heuristics](https://arxiv.org/abs/2511.08544) | 2025 | arXiv 2511.08544 | core | listed | Isotropic-Gaussian embedding regularizer (SIGReg) that removes stop-grad/EMA heuristics. Co-author overlap with SkyJEPA; likely the training objective to start from. |
| [A Path Towards Autonomous Machine Intelligence](https://openreview.net/forum?id=BZ5a1r-kVsf) | 2022 | OpenReview position paper | core | known | Advisor's #1. Defines JEPA, energy-based world models, and the hierarchical world model + cost + planner architecture this project instantiates. Read for the 'what should the latent keep or reject' framing. |
| [V-JEPA 2.1: Unlocking Dense Features in Video Self-Supervised Learning](https://arxiv.org/abs/2603.14482) | 2026 | arXiv 2603.14482 | key | listed | Dense (patch-level) features matter for geometry; candidate frozen RGB encoder. |
| [seq-JEPA: Autoregressive Predictive Learning of Invariant-Equivariant World Models](https://arxiv.org/abs/2505.03176) | 2025 | arXiv 2505.03176 | key | listed | Learns representations that are equivariant to actions (e.g. viewpoint changes) and invariant otherwise. Equivariance to ego-motion is what makes pose decodable. |
| [Revisiting Feature Prediction for Learning Visual Representations from Video (V-JEPA)](https://arxiv.org/abs/2404.08471) | 2024 | TMLR 2024 | key | known | Video JEPA; temporal prediction in latent space. |
| [MC-JEPA: A Joint-Embedding Predictive Architecture for Self-Supervised Learning of Motion and Content Features](https://arxiv.org/abs/2307.12698) | 2023 | arXiv 2307.12698 | key | known | Joint optical-flow and content learning in one JEPA encoder. Closest JEPA ancestor to an ego-motion-aware visual encoder. |
| [A Generalization Theory for JEPA-Based World Models](https://arxiv.org/abs/2606.27014) | 2026 | arXiv 2606.27014 | background | listed | Theory of when JEPA world models generalize; useful framing for the paper's analysis section. |
| [Self-Supervised Learning from Images with a Joint-Embedding Predictive Architecture (I-JEPA)](https://arxiv.org/abs/2301.08243) | 2023 | CVPR 2023 | background | known | First image JEPA; masking-in-latent-space recipe. |
| [DINOv2: Learning Robust Visual Features without Supervision](https://arxiv.org/abs/2304.07193) | 2023 | TMLR 2024 | background | known | Default frozen visual backbone for DINO-WM, AnyLoc and SALAD. |
| [VICReg: Variance-Invariance-Covariance Regularization for Self-Supervised Learning](https://arxiv.org/abs/2105.04906) | 2022 | ICLR 2022 | background | known | The anti-collapse regularizer used in many JEPA world models (the covariance term mentioned in EECS 216). |

Also relevant here: [SkyJEPA: Learning Long-Horizon World Models for Zero-Shot Sim-to-Real Control of Quadrotors](https://arxiv.org/abs/2606.23444), [H-JEPA: End-to-End Learning of Hierarchical World Models for Visual Planning](https://arxiv.org/abs/2610.06805), [SeeSE3: Emergence of 3D Space in Vision Features](https://arxiv.org/abs/2607.14228), [Automated Construction of Cognitive Maps with Visual Predictive Coding](https://arxiv.org/abs/2308.10913)

### Latent world models and planning

Action-conditioned predictors in latent space, used for planning with CEM/MPPI/gradient MPC.

| Paper | Year | Venue | Tier | Status | Why it matters |
|---|---|---|---|---|---|
| [H-JEPA: End-to-End Learning of Hierarchical World Models for Visual Planning](https://arxiv.org/abs/2610.06805) | 2026 | arXiv 2610.06805 | core | checked | Advisor's #4. A stack of action-conditioned JEPAs trained end-to-end, each level predicting further ahead at a coarser time stride; higher-level predictions become subgoals for the level below. Beats flat LeWM at lower planning compute (Visual AntMaze 18% to 73% with three levels); adds an inverse-dynamics loss. Template for combining local reactive and global navigation. |
| [Latent World Models with Monotone Planning Costs for Image-Goal Navigation](https://arxiv.org/abs/2608.09073) | 2026 | arXiv 2608.09073 | core | checked | Shows latent cosine costs can be mis-ordered and mislead CEM; adds a monotone cost-ranking loss. Beats NWM and DINO-WM. Evidence for the 'noisy latent is a bad cost' observation from the Dec 11 plan. |
| [DINO-WM: World Models on Pre-trained Visual Features enable Zero-shot Planning](https://arxiv.org/abs/2411.04983) | 2025 | ICML 2025 | core | listed | Frozen DINOv2 patch features + ViT predictor + CEM planning. The standard baseline for JEPA-style world models; also the frozen-encoder option for this project. |
| [Learning from Reward-Free Offline Data: A Case for Planning with Latent Dynamics Models (PLDM)](https://arxiv.org/abs/2502.14819) | 2025 | NeurIPS 2025, arXiv 2502.14819 | core | listed | JEPA latent dynamics trained on reward-free offline navigation data generalizes better than offline RL. Shares SkyJEPA's second author; the closest methodological template for offline-collected GenesisSim trajectories. |
| [What Drives Success in Physical Planning with Joint-Embedding Predictive World Models?](https://arxiv.org/abs/2512.24497) | 2025 | arXiv 2512.24497 | core | checked | Advisor's #5. Systematic ablation of JEPA-WM design choices (architecture, objective, planner) on navigation and manipulation; beats DINO-WM and V-JEPA-2-AC. Use as the design checklist. Code, data and checkpoints released. |
| [Keeping JEPA World Models Plannable When Little of the Frame Moves](https://arxiv.org/abs/2610.03137) | 2026 | arXiv 2610.03137 | key | checked | LeWM's encoder becomes action-insensitive when little of the frame responds to actions; probes cannot decode positions. One inverse-dynamics auxiliary loss fixes it. Directly relevant to making pose decodable from ego-motion. |
| [Does Latent Planning Survive Point Clouds? Action-Conditioned JEPA World Models for Geometric Observations and Goals](https://arxiv.org/abs/2608.29434) | 2026 | arXiv 2608.29434 | key | checked | JEPA world models on point clouds roughly match image models; adds a target-to-latent module so goals can be given as 3D poses. Relevant for the depth branch and for metric goals. |
| [GLaM: Training a Latent World Model over Global Spatiotemporal Memory for Active Exploration and Navigation](https://arxiv.org/abs/2609.14561) | 2026 | arXiv 2609.14561 | key | checked | Latent world model over map tokens (global memory) for ObjectNav. Example of a world model with an explicit memory, but it is given the robot pose. |
| [Navigation World Models](https://arxiv.org/abs/2412.03572) | 2025 | CVPR 2025 | key | known | Diffusion video world model conditioned on navigation actions, used for MPC and trajectory ranking. Pixel-space counterpoint to JEPA. |
| [TD-MPC2: Scalable, Robust World Models for Continuous Control](https://arxiv.org/abs/2310.16828) | 2024 | ICLR 2024 | key | known | Decoder-free latent world model with MPPI planning and a learned value. Closest RL-flavoured cousin of a JEPA + MPPI stack. |
| [Hierarchical Planning with Latent World Models](https://arxiv.org/abs/2604.03208) | 2026 | arXiv 2604.03208 | background | listed | Hierarchical world model (HWM) baseline used by H-JEPA; relevant to stage 3. |
| [ActWorld-JEPA: Action-Conditioned JEPA World Models Meet Latent Planning for End-to-End Autonomous Driving](https://arxiv.org/abs/2611.16579) | 2026 | arXiv 2611.16579 | background | listed | JEPA world model + latent planning at driving scale (NAVSIM, nuScenes). |
| [Mastering Diverse Domains through World Models (DreamerV3)](https://arxiv.org/abs/2301.04104) | 2023 | arXiv 2301.04104 (Nature 2025) | background | known | Reconstruction-based RSSM world model with actor-critic in imagination. The non-JEPA reference that most aerial world-model papers build on. |
| [Learning Latent Dynamics for Planning from Pixels (PlaNet)](https://arxiv.org/abs/1811.04551) | 2019 | ICML 2019 | background | known | RSSM latent dynamics with CEM planning; the template for latent MPC. |

Also relevant here: [SkyJEPA: Learning Long-Horizon World Models for Zero-Shot Sim-to-Real Control of Quadrotors](https://arxiv.org/abs/2606.23444), AvoidJEPA (lab work in progress), [LeWorldModel: Stable End-to-End Joint-Embedding Predictive Architecture from Pixels](https://arxiv.org/abs/2603.19312), [What Can Latent World Models Know? Physical Information in Multimodal Predictive Representations](https://arxiv.org/abs/2607.27017), [J-LAW: Joint Localization and Action-Conditioned World Modeling via Coupled Latent Factor Graphs](https://arxiv.org/abs/2606.28712), [AquaJEPA: Action-Conditioned Multimodal Predictive Representations for Underwater Robot Dynamics](https://arxiv.org/abs/2607.29393), [MAD: Mapping-Aware World Models for Agile Quadrotor Flight](https://arxiv.org/abs/2606.04534), [V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning](https://arxiv.org/abs/2506.09985), [Self-Supervised Camera-Controllable World Models with Latent Transform Attention](https://arxiv.org/abs/2612.15909), [Flying on Imagination: DreamerV3-Style World Models under Environment Distribution Shift for Quadrotor Navigation](https://arxiv.org/abs/2606.05015), [A Generalization Theory for JEPA-Based World Models](https://arxiv.org/abs/2606.27014), [Policy-Guided World Model Planning for Language-Conditioned Visual Navigation](https://arxiv.org/abs/2603.25981), [DiffDreamer: Coupling World Models with Differentiable Simulation for Agile Quadrotor Control](https://arxiv.org/abs/2610.31617)

### Learned VO, VIO and inertial odometry

End-to-end and hybrid networks that estimate ego-motion from camera and IMU. The direct competitor to implicit localization.

| Paper | Year | Venue | Tier | Status | Why it matters |
|---|---|---|---|---|---|
| [DeepVIO: Self-supervised Deep Learning of Monocular Visual Inertial Odometry using 3D Geometric Constraints](https://arxiv.org/abs/1906.11435) | 2019 | IROS 2019 | core | known | Named in the Dec 11 plan as the related prior work. Self-supervised learned VIO from stereo geometric constraints; fuses optical-flow and IMU features. |
| [Selective Sensor Fusion for Neural Visual-Inertial Odometry](https://arxiv.org/abs/1903.01534) | 2019 | CVPR 2019 | core | known | Soft/hard attention masks decide how much to trust each modality per step; robust to blur, occlusion and IMU degradation. The cleanest template for a learned fuser. |
| [One-VIO: Intrinsics and Extrinsics Calibration-Free Learned Visual-Inertial Odometry for Any Lens](https://arxiv.org/abs/2612.12068) | 2026 | arXiv 2612.12068 | key | listed | Posted this month. Calibration-free learned VIO; strongest current learned-VIO baseline candidate. Read for the weekly update. |
| [AirIO: Learning Inertial Odometry with Enhanced IMU Feature Observability](https://arxiv.org/abs/2501.15659) | 2025 | arXiv 2501.15659 | key | listed | Learned inertial odometry for drones; argues body-frame IMU representation improves observability. Directly informs how to encode IMU tokens. |
| [Learned Inertial Odometry for Autonomous Drone Racing](https://arxiv.org/abs/2210.15287) | 2023 | RA-L 2023 | key | known | Learned IO with thrust inputs for aggressive quadrotor flight. Shows using commands (actions) as inputs helps, which matters for an action-conditioned predictor. |
| [Deep Patch Visual Odometry (DPVO)](https://arxiv.org/abs/2208.04726) | 2023 | NeurIPS 2023 | key | known | Fast sparse-patch learned VO; a realistic learned-VO baseline on embedded hardware. |
| [DROID-SLAM: Deep Visual SLAM for Monocular, Stereo, and RGB-D Cameras](https://arxiv.org/abs/2108.10869) | 2021 | NeurIPS 2021 | key | known | Learned features + differentiable bundle adjustment; strong RGB-D baseline. |
| [TLIO: Tight Learned Inertial Odometry](https://arxiv.org/abs/2007.01867) | 2020 | RA-L 2020 | key | known | Network regresses displacement + uncertainty from IMU windows, fused in an EKF. Hybrid learned/classical pattern. |
| [VINet: Visual-Inertial Odometry as a Sequence-to-Sequence Learning Problem](https://arxiv.org/abs/1701.08376) | 2017 | AAAI 2017 | key | known | First end-to-end learned VIO: CNN visual features + LSTM IMU features fused in a recurrent core. The architectural ancestor of 'encoder per modality + fuser'. |
| [DB-VIO: Dual-Branch Visual Inertial Odometry with Enhanced Visual-Inertial Representation](https://arxiv.org/abs/2607.22123) | 2026 | arXiv 2607.22123 | background | listed | Recent learned VIO focused on the joint visual-inertial representation. |
| [MDE-VIO: Enhancing Visual-Inertial Odometry Using Learned Depth Priors](https://arxiv.org/abs/2602.11323) | 2026 | arXiv 2602.11323 | background | listed | Depth priors in VIO; relevant to how much the depth channel helps. |
| [Tight Learned Event-Inertial Odometry (TLEIO)](https://arxiv.org/abs/2610.33356) | 2026 | arXiv 2610.33356 | background | listed | Transformer for event + IMU odometry; transformer fusion design reference. |
| [Awesome Learning-based VO/VIO (survey list)](https://github.com/KwanWaiPang/Awesome-Learning-based-VO-VIO) | 2026 | GitHub list | background | listed | Maintained list of learned odometry papers; use to fill gaps in this area. |
| [AirIMU: Learning Uncertainty Propagation for Inertial Odometry](https://arxiv.org/abs/2310.04874) | 2023 | arXiv 2310.04874 | background | listed | Learned IMU error correction with uncertainty, plug-in to classical pipelines. |
| [DeepVO: Towards End-to-End Visual Odometry with Deep Recurrent CNNs](https://arxiv.org/abs/1709.08429) | 2017 | ICRA 2017 | background | known | First widely used end-to-end VO; CNN + LSTM regressing pose. |

Also relevant here: [AquaJEPA: Action-Conditioned Multimodal Predictive Representations for Underwater Robot Dynamics](https://arxiv.org/abs/2607.29393), [LA-Pose: Latent Action Pretraining Meets Pose Estimation](https://openaccess.thecvf.com/content/CVPR2026/papers/Wang_LA-Pose_Latent_Action_Pretraining_Meets_Pose_Estimation_CVPR_2026_paper.pdf), [MC-JEPA: A Joint-Embedding Predictive Architecture for Self-Supervised Learning of Motion and Content Features](https://arxiv.org/abs/2307.12698), [Geometry-Aware Learning of Maps for Camera Localization (MapNet)](https://arxiv.org/abs/1712.03342), [Champion-Level Drone Racing Using Deep Reinforcement Learning](https://www.nature.com/articles/s41586-023-06419-4)

### Classical VIO and SLAM

Filter and optimization based state estimation that AvoidJEPA currently depends on. Baselines and ground-truth generators.

| Paper | Year | Venue | Tier | Status | Why it matters |
|---|---|---|---|---|---|
| [ORB-SLAM3: An Accurate Open-Source Library for Visual, Visual-Inertial and Multi-Map SLAM](https://arxiv.org/abs/2007.11898) | 2021 | T-RO 2021 | key | known | Classical VI-SLAM with relocalization and multi-map; the baseline for 'localize in a known map'. |
| [VINS-Mono: A Robust and Versatile Monocular Visual-Inertial State Estimator](https://arxiv.org/abs/1708.03852) | 2018 | T-RO 2018 | key | known | Standard optimization-based VIO baseline on drones. |
| [On-Manifold Preintegration for Real-Time Visual-Inertial Odometry](https://arxiv.org/abs/1512.02363) | 2017 | T-RO 2017 | key | known | IMU preintegration: the right way to summarize IMU between frames. Good inductive bias for an IMU encoder. |
| [A Multi-State Constraint Kalman Filter for Vision-aided Inertial Navigation (MSCKF)](https://ieeexplore.ieee.org/document/4209642) | 2007 | ICRA 2007 | background | known | Canonical filter-based VIO. |

Also relevant here: [J-LAW: Joint Localization and Action-Conditioned World Modeling via Coupled Latent Factor Graphs](https://arxiv.org/abs/2606.28712), [DROID-SLAM: Deep Visual SLAM for Monocular, Stereo, and RGB-D Cameras](https://arxiv.org/abs/2108.10869), [VGGT-SLAM 2.0: Real-time Dense Feed-forward Scene Reconstruction](https://arxiv.org/abs/2601.19887), [MASt3R-SLAM: Real-Time Dense SLAM with 3D Reconstruction Priors](https://arxiv.org/abs/2412.12392)

### Geometry inside learned representations

Probing whether pose, velocity and SE(3) structure are recoverable from frozen embeddings. Core to the hypothesis that metric state survives in noisy latents.

| Paper | Year | Venue | Tier | Status | Why it matters |
|---|---|---|---|---|---|
| [SeeSE3: Emergence of 3D Space in Vision Features](https://arxiv.org/abs/2607.14228) | 2026 | arXiv 2607.14228 | core | checked | Self-supervised vision models have latent subspaces where feature differences track relative camera motion (SE(3)) via a light adapter. Strongest evidence for the project's hypothesis; its probes are a ready evaluation protocol. |
| [What Can Latent World Models Know? Physical Information in Multimodal Predictive Representations](https://arxiv.org/abs/2607.27017) | 2026 | arXiv 2607.27017 | core | checked | Action-conditioned multimodal JEPAs: a quantity becomes linearly decodable when its modality is a prediction target, not merely an input; longer horizons improve position and velocity readout. Direct design guidance for the fuser and for whether to predict IMU. |
| [LA-Pose: Latent Action Pretraining Meets Pose Estimation](https://openaccess.thecvf.com/content/CVPR2026/papers/Wang_LA-Pose_Latent_Action_Pretraining_Meets_Pose_Estimation_CVPR_2026_paper.pdf) | 2026 | CVPR 2026 | key | listed | Latent-action pretraining transferred to camera pose estimation: evidence that action/motion latents carry pose. |
| [Self-Supervised Camera-Controllable World Models with Latent Transform Attention](https://arxiv.org/abs/2612.15909) | 2026 | arXiv 2612.15909 | key | listed | Posted this month. Camera motion as a latent transform inside a world model, learned without pose labels. |

Also relevant here: [SkyJEPA: Learning Long-Horizon World Models for Zero-Shot Sim-to-Real Control of Quadrotors](https://arxiv.org/abs/2606.23444), [Automated Construction of Cognitive Maps with Visual Predictive Coding](https://arxiv.org/abs/2308.10913), [V-JEPA 2.1: Unlocking Dense Features in Video Self-Supervised Learning](https://arxiv.org/abs/2603.14482), [Keeping JEPA World Models Plannable When Little of the Frame Moves](https://arxiv.org/abs/2610.03137), [seq-JEPA: Autoregressive Predictive Learning of Invariant-Equivariant World Models](https://arxiv.org/abs/2505.03176), [VGGT: Visual Geometry Grounded Transformer](https://arxiv.org/abs/2503.11651), [Emergence of Maps in the Memories of Blind Navigation Agents](https://arxiv.org/abs/2301.13261), [PoseNet: A Convolutional Network for Real-Time 6-DOF Camera Relocalization](https://arxiv.org/abs/1505.07427)

### Implicit maps and cognitive maps

Maps that emerge inside predictive or recurrent agents, latent SLAM, place-cell style codes.

| Paper | Year | Venue | Tier | Status | Why it matters |
|---|---|---|---|---|---|
| [J-LAW: Joint Localization and Action-Conditioned World Modeling via Coupled Latent Factor Graphs](https://arxiv.org/abs/2606.28712) | 2026 | arXiv 2606.28712 | core | checked | Closest prior work to the starting experiment: metric poses, JEPA latents (frozen LeWM) and persistent latent landmarks in one factor graph with latent loop closures. Leaves full metric localization gains and closed-loop planning as future work, which is the project's opening. |
| [Automated Construction of Cognitive Maps with Visual Predictive Coding](https://arxiv.org/abs/2308.10913) | 2024 | Nature Machine Intelligence 2024 | core | listed | A next-frame predictive model in Minecraft builds latent codes from which position is decodable, without pose labels. The most direct evidence that prediction alone yields localization. |
| [LatentSLAM: Unsupervised Multi-Sensor Representation Learning for Localization and Mapping](https://scholar.google.com/scholar?q=LatentSLAM+Unsupervised+Multi-Sensor+Representation+Learning+for+Localization+and+Mapping) | 2021 | ICRA 2021 | core | known | Generative latent state from camera, lidar and radar used as nodes in a topological map for localization. The closest older precedent to 'fused latent as state estimator'. |
| [Emergence of Maps in the Memories of Blind Navigation Agents](https://arxiv.org/abs/2301.13261) | 2023 | ICLR 2023 | key | known | Agents with only egomotion inputs build decodable maps in LSTM memory. Probing methodology for implicit localization. |
| [Shared Spatial Memory Through Predictive Coding](https://arxiv.org/abs/2511.04235) | 2025 | arXiv 2511.04235 | background | listed | Predictive coding spatial memory shared across agents; ties to the multi-agent direction from EECS 216. |
| [Clone-Structured Graph Representations Enable Flexible Learning and Vicarious Evaluation of Cognitive Maps](https://www.nature.com/articles/s41467-021-22559-5) | 2021 | Nature Communications 2021 | background | known | Sequence-learned latent graphs that localize by disambiguating aliased observations. |
| [Vector-based Navigation using Grid-like Representations in Artificial Agents](https://www.nature.com/articles/s41586-018-0102-6) | 2018 | Nature 2018 | background | known | Grid-cell-like codes emerge from path integration of velocity. Biological analogue of implicit VIO. |

Also relevant here: [MAD: Mapping-Aware World Models for Agile Quadrotor Flight](https://arxiv.org/abs/2606.04534), [GLaM: Training a Latent World Model over Global Spatiotemporal Memory for Active Exploration and Navigation](https://arxiv.org/abs/2609.14561)

### Place recognition and relocalization

Retrieval and regression methods for localizing in a known environment. The recall/landmark part of the starting experiment.

| Paper | Year | Venue | Tier | Status | Why it matters |
|---|---|---|---|---|---|
| [MegaLoc: One Retrieval to Place Them All](https://arxiv.org/abs/2502.17237) | 2025 | arXiv 2502.17237 | key | listed | Current general-purpose retrieval model for VPR and visual localization; off-the-shelf recall baseline. |
| [AnyLoc: Towards Universal Visual Place Recognition](https://arxiv.org/abs/2308.00688) | 2023 | RA-L 2023 | key | known | Training-free VPR from DINOv2 features + VLAD. Shows foundation features already support recall-based localization. |
| [Accelerated Coordinate Encoding: Learning to Relocalize in Minutes using RGB and Poses (ACE)](https://arxiv.org/abs/2305.14059) | 2023 | CVPR 2023 | key | known | Scene-specific head on a frozen backbone learns a map in minutes. Closest analogue of 'a small head on frozen JEPA features memorizes a known environment'. |
| [Geometry-Aware Learning of Maps for Camera Localization (MapNet)](https://arxiv.org/abs/1712.03342) | 2018 | CVPR 2018 | key | known | Pose regression with relative-motion (VO) constraints and unlabeled sequences; adds odometry to a learned map. |
| [PoseNet: A Convolutional Network for Real-Time 6-DOF Camera Relocalization](https://arxiv.org/abs/1505.07427) | 2015 | ICCV 2015 | key | known | Absolute pose regression: a network memorizes a known scene and regresses pose. The simplest form of 'localization in representation'; its failure modes (it behaves like retrieval) are a cautionary baseline. |
| [Reloc3r: Large-Scale Training of Relative Camera Pose Regression for Generalizable, Fast, and Accurate Visual Localization](https://arxiv.org/abs/2412.08376) | 2025 | CVPR 2025 | background | known | Relative pose regression against retrieved database images; generalizes to unseen scenes. |
| [Optimal Transport Aggregation for Visual Place Recognition (SALAD)](https://arxiv.org/abs/2311.15937) | 2024 | CVPR 2024 | background | known | Fine-tuned DINOv2 with optimal-transport aggregation; strong VPR baseline. |
| [Visual Camera Re-Localization from RGB and RGB-D Images Using DSAC](https://arxiv.org/abs/2002.12324) | 2021 | T-PAMI 2021 | background | known | Scene coordinate regression with RGB-D support; accurate known-scene relocalization. |
| [NetVLAD: CNN Architecture for Weakly Supervised Place Recognition](https://arxiv.org/abs/1511.07247) | 2016 | CVPR 2016 | background | known | The aggregation layer behind most learned place recognition. |

Also relevant here: [J-LAW: Joint Localization and Action-Conditioned World Modeling via Coupled Latent Factor Graphs](https://arxiv.org/abs/2606.28712), [ORB-SLAM3: An Accurate Open-Source Library for Visual, Visual-Inertial and Multi-Map SLAM](https://arxiv.org/abs/2007.11898)

### 3D foundation models

Feed-forward geometry networks (DUSt3R, VGGT) that give pose and depth from images; strong pretrained encoders and baselines.

| Paper | Year | Venue | Tier | Status | Why it matters |
|---|---|---|---|---|---|
| [VGGT: Visual Geometry Grounded Transformer](https://arxiv.org/abs/2503.11651) | 2025 | CVPR 2025 | key | known | One transformer outputs cameras, depth and points for many views. A geometry-supervised encoder to compare against self-supervised JEPA features. |
| [VGGT-SLAM 2.0: Real-time Dense Feed-forward Scene Reconstruction](https://arxiv.org/abs/2601.19887) | 2026 | arXiv 2601.19887 | background | listed | Real-time SLAM from VGGT; a feed-forward localization baseline. |
| [MASt3R-SLAM: Real-Time Dense SLAM with 3D Reconstruction Priors](https://arxiv.org/abs/2412.12392) | 2025 | CVPR 2025 | background | known | SLAM on top of a 3D foundation model. |
| [DUSt3R: Geometric 3D Vision Made Easy](https://arxiv.org/abs/2312.14132) | 2024 | CVPR 2024 | background | known | Pairwise pointmap regression; start of feed-forward geometry. |

Also relevant here: [Reloc3r: Large-Scale Training of Relative Camera Pose Regression for Generalizable, Fast, and Accurate Visual Localization](https://arxiv.org/abs/2412.08376), [DINOv2: Learning Robust Visual Features without Supervision](https://arxiv.org/abs/2304.07193)

### Multimodal sensor fusion

How to combine RGB, depth and IMU tokens; modality dropout; validity masks; IMU as action vs observation.

| Paper | Year | Venue | Tier | Status | Why it matters |
|---|---|---|---|---|---|
| [AquaJEPA: Action-Conditioned Multimodal Predictive Representations for Underwater Robot Dynamics](https://arxiv.org/abs/2607.29393) | 2026 | arXiv 2607.29393 | core | checked | Multimodal action-conditioned JEPA (RGB, sonar, proprioception) with explicit sensor-validity masks, feeding a receding-horizon planner; evaluated under DVL dropout. The nearest architecture to 'encoder per modality + fuser + planner' outside aerial robots. |
| [ImageBind: One Embedding Space To Bind Them All](https://arxiv.org/abs/2305.05665) | 2023 | CVPR 2023 | background | known | Aligns six modalities including depth and IMU in one space via images. Shows IMU can live in a shared embedding. |
| [MultiMAE: Multi-modal Multi-task Masked Autoencoders](https://arxiv.org/abs/2204.01678) | 2022 | ECCV 2022 | background | known | Masked pretraining across RGB, depth and semantics; recipe for cross-modal token masking. |

Also relevant here: [What Can Latent World Models Know? Physical Information in Multimodal Predictive Representations](https://arxiv.org/abs/2607.27017), [LatentSLAM: Unsupervised Multi-Sensor Representation Learning for Localization and Mapping](https://scholar.google.com/scholar?q=LatentSLAM+Unsupervised+Multi-Sensor+Representation+Learning+for+Localization+and+Mapping), [Selective Sensor Fusion for Neural Visual-Inertial Odometry](https://arxiv.org/abs/1903.01534), [Does Latent Planning Survive Point Clouds? Action-Conditioned JEPA World Models for Geometric Observations and Goals](https://arxiv.org/abs/2608.29434), [VINet: Visual-Inertial Odometry as a Sequence-to-Sequence Learning Problem](https://arxiv.org/abs/1701.08376), [DB-VIO: Dual-Branch Visual Inertial Odometry with Enhanced Visual-Inertial Representation](https://arxiv.org/abs/2607.22123)

### Learned quadrotor flight and aerial world models

Agile flight from learned policies and world models; where the system will be deployed.

| Paper | Year | Venue | Tier | Status | Why it matters |
|---|---|---|---|---|---|
| [SkyJEPA: Learning Long-Horizon World Models for Zero-Shot Sim-to-Real Control of Quadrotors](https://arxiv.org/abs/2606.23444) | 2026 | arXiv 2606.23444 | core | checked | Advisor's #2 and the project's parent. The project's parent. JEPA latent dynamics for quadrotors, a physics-inspired prober from frozen latents to physical state, sampling-based control on embedded hardware, zero-shot sim-to-real. Code: github.com/arplaboratory/SkyJEPA. Depends on external state estimates, which this project aims to remove. |
| AvoidJEPA (lab work in progress) | 2026 | not public | core | known | Obstacle avoidance via future depth prediction on top of SkyJEPA. No public paper found on 2026-12-12; still relies on classical state estimation, which stage 1 of this project removes. Add the paper or repo link here once available. |
| [MAD: Mapping-Aware World Models for Agile Quadrotor Flight](https://arxiv.org/abs/2606.04534) | 2026 | arXiv 2606.04534 | core | checked | Dreamer-style world model that reconstructs robocentric occupancy/visibility grids from RealSense D435i depth; 5 m/s real forest flight. Still uses VIO at deployment: a direct comparison point for removing it. |
| [Flying on Imagination: DreamerV3-Style World Models under Environment Distribution Shift for Quadrotor Navigation](https://arxiv.org/abs/2606.05015) | 2026 | arXiv 2606.05015 | key | checked | Depth-based quadrotor navigation with DreamerV3, flown for seconds on imagined state alone. Policy inputs still include estimated position and velocity from IMU + radar. |
| [Learning High-Speed Flight in the Wild](https://arxiv.org/abs/2110.05113) | 2021 | Science Robotics 2021 | key | known | Depth + VIO state to policy, trained in sim, zero-shot real; the reference for learned obstacle avoidance at speed. |
| [DiffDreamer: Coupling World Models with Differentiable Simulation for Agile Quadrotor Control](https://arxiv.org/abs/2610.31617) | 2026 | arXiv 2610.31617 | background | checked | World model for external dynamics + differentiable sim for ego dynamics. Real flights use motion capture, not onboard estimation. |
| [Learning Vision-Based Agile Flight via Differentiable Physics](https://arxiv.org/abs/2407.10648) | 2025 | Nature Machine Intelligence 2025 | background | known | Depth-only swarm flight policies trained by differentiable simulation, without a map. |
| [Champion-Level Drone Racing Using Deep Reinforcement Learning](https://www.nature.com/articles/s41586-023-06419-4) | 2023 | Nature 2023 | background | known | Learned residual model on top of VIO for racing; shows where state estimation limits agile flight. |

Also relevant here: [SkyJEPA code](https://github.com/arplaboratory/SkyJEPA), [AirIO: Learning Inertial Odometry with Enhanced IMU Feature Observability](https://arxiv.org/abs/2501.15659), [Learned Inertial Odometry for Autonomous Drone Racing](https://arxiv.org/abs/2210.15287)

### Goal-image and language navigation

Stages 2 and 3 of the plan: goal-conditioned egocentric navigation and language-conditioned planning.

| Paper | Year | Venue | Tier | Status | Why it matters |
|---|---|---|---|---|---|
| [Policy-Guided World Model Planning for Language-Conditioned Visual Navigation](https://arxiv.org/abs/2603.25981) | 2026 | CVPR 2026 Workshops, arXiv 2603.25981 | background | listed | Language-conditioned planning with a world model; stage 3 reference. |
| [NoMaD: Goal Masked Diffusion Policies for Navigation and Exploration](https://arxiv.org/abs/2310.07896) | 2024 | ICRA 2024 | background | known | Diffusion policy for goal-conditioned navigation and exploration; common baseline. |
| [GNM: A General Navigation Model to Drive Any Robot](https://arxiv.org/abs/2210.03370) | 2023 | ICRA 2023 | background | known | Cross-embodiment goal-image navigation; source of the GNM datasets. |
| [ViNT: A Foundation Model for Visual Navigation](https://arxiv.org/abs/2306.14846) | 2023 | CoRL 2023 | background | known | Transformer goal-image navigation with topological graphs. |

Also relevant here: [H-JEPA: End-to-End Learning of Hierarchical World Models for Visual Planning](https://arxiv.org/abs/2610.06805), [Latent World Models with Monotone Planning Costs for Image-Goal Navigation](https://arxiv.org/abs/2608.09073), [DINO-WM: World Models on Pre-trained Visual Features enable Zero-shot Planning](https://arxiv.org/abs/2411.04983), [Learning from Reward-Free Offline Data: A Case for Planning with Latent Dynamics Models (PLDM)](https://arxiv.org/abs/2502.14819), [GLaM: Training a Latent World Model over Global Spatiotemporal Memory for Active Exploration and Navigation](https://arxiv.org/abs/2609.14561), [Navigation World Models](https://arxiv.org/abs/2412.03572), [Hierarchical Planning with Latent World Models](https://arxiv.org/abs/2604.03208)

### Sampling-based MPC and safety in latent space

MPPI/CEM over learned dynamics, planning costs, and keeping latents on-manifold.

| Paper | Year | Venue | Tier | Status | Why it matters |
|---|---|---|---|---|---|
| [Information Theoretic MPC for Model-Based Reinforcement Learning (MPPI)](https://ieeexplore.ieee.org/document/7989202) | 2017 | ICRA 2017 | key | known | The MPPI algorithm used for planning over learned dynamics. |
| [Generalizing Safety Beyond Collision-Avoidance via Latent-Space Reachability Analysis](https://arxiv.org/abs/2502.00935) | 2025 | RSS 2025 | background | known | Safety filters in a world model's latent space (Bajcsy group, mentioned in EECS 216). |

Also relevant here: [Latent World Models with Monotone Planning Costs for Image-Goal Navigation](https://arxiv.org/abs/2608.09073), [What Drives Success in Physical Planning with Joint-Embedding Predictive World Models?](https://arxiv.org/abs/2512.24497), [TD-MPC2: Scalable, Robust World Models for Continuous Control](https://arxiv.org/abs/2310.16828)

### Simulation and tooling

Simulators, datasets and code bases for the first experiments.

| Paper | Year | Venue | Tier | Status | Why it matters |
|---|---|---|---|---|---|
| [SkyJEPA code](https://github.com/arplaboratory/SkyJEPA) | 2026 | GitHub | key | checked | Starting code base: encoder, predictor, prober, sampling-based controller. |
| [Genesis: A Generative and Universal Physics Engine for Robotics and Beyond](https://github.com/Genesis-Embodied-AI/Genesis) | 2025 | GitHub | key | listed | The simulator named for the first experiments (RGB + depth, simulated RealSense). |
