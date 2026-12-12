# Daily reading plan: implicit VIO in representation space

One reading a day starting Friday 2026-12-18, posted in the "Recommend daily readings" thread at 4:52 AM PT.
Goal: get Gard up to speed before the collaboration starts in the new year.
Readings 1 to 5 are the advisor's list, in the advisor's order. After that the order builds from JEPA foundations, through learned VIO and localization, to planning with learned state.
Swap in papers from the "Map implicit VIO research landscape" collection where they fit.
Log every reading actually posted in `reading-log.md` so nothing repeats.

## Guiding questions (from the advisor; each daily post ties the paper to one or more)
- Q1. How can world models help aerial navigation, both local reactive (obstacle avoidance) and global (target search, exploration, instruction following)?
- Q2. How to train JEPAs for egocentric navigation: what distribution should the compact latent space assume to maximize information, and what should it keep or reject?
- Q3. How to collect training data: simulation, and can pretrained encoders relax real-world data needs?
- Q4. How to inject localization information into the representations? (most relevant to Gard)

## Part 1: advisor's list (Dec 18 to 22)
1. LeCun, "A Path Towards Autonomous Machine Intelligence" v0.9.2 (2022): https://www.alphaxiv.org/pdf/2603.a-path-towards-autonomous-machine-intelligence
2. "SkyJEPA: Learning Long-Horizon World Models for Zero-Shot Sim-to-Real Control of Quadrotors": https://arxiv.org/pdf/2606.23444
3. "LeWorldModel: Stable End-to-End Joint-Embedding Predictive Architecture from Pixels": https://arxiv.org/pdf/2603.19312v1
4. "H-JEPA: End-to-End Learning of Hierarchical World Models for Visual Planning": https://arxiv.org/pdf/2610.06805
5. "What Drives Success in Physical Planning with Joint-Embedding Predictive World Models": https://arxiv.org/pdf/2512.24497

## Part 2: more JEPA and latent world models (Dec 23 to 28)
6. Assran et al., I-JEPA (CVPR 2023): predicting in representation space, no pixel reconstruction (Q2)
7. Bardes et al., V-JEPA (2024): video JEPA, temporal prediction in latent space (Q2)
8. Assran et al., V-JEPA 2 (2025): action-conditioned latent world model and planning with it (Q1)
9. Zhou et al., DINO-WM (2024): world models on frozen pretrained features, latent MPC (Q3)
10. Bar et al., Navigation World Models (CVPR 2025): goal-image navigation by planning in a learned model (Q1)
11. Hansen et al., TD-MPC2 (2024): latent MPC with a learned model, MPPI-style planning

## Part 3: learned odometry and VIO (Dec 29 to Jan 4)
12. Forster et al., IMU preintegration on manifold (TRO 2017): the classical baseline the fuser replaces
13. Qin et al., VINS-Mono (TRO 2018): what a classical VIO pipeline does end to end
14. Wang et al., DeepVO (ICRA 2017): end-to-end learned visual odometry
15. Clark et al., VINet (AAAI 2017): first learned visual-inertial fusion (Q4)
16. Han et al., DeepVIO (IROS 2019): self-supervised learned VIO, closest prior work (Q4)
17. Chen et al., Selective Sensor Fusion (CVPR 2019): learned gating over visual and inertial features (Q4)
18. Liu et al., TLIO (RA-L 2020): learned inertial odometry

## Part 4: learned SLAM, localization and recall (Jan 5 onward)
19. Teed and Deng, DROID-SLAM (NeurIPS 2021)
20. Teed et al., DPVO (NeurIPS 2023)
21. Kendall et al., PoseNet (ICCV 2015) and Sattler et al. on limits of absolute pose regression (CVPR 2019) (Q4)
22. Brachmann et al., ACE scene coordinate regression (CVPR 2023): fast map-specific localization (Q4)
23. Arandjelovic et al., NetVLAD (CVPR 2016) and Keetha et al., AnyLoc (RA-L 2023): recall-based place recognition (Q3, Q4)
24. Shah et al., ViNT (CoRL 2023) / Sridhar et al., NoMaD (2024): goal-image navigation foundation models (Q1)
25. Williams et al., information-theoretic MPPI (ICRA 2017 / TRO 2018)

## Later candidates
- Hafner et al., DreamerV3; Ha and Schmidhuber, World Models
- RGB-D and depth-specific learned odometry
- Language-conditioned planning with latent world models (Q1, stage 3 of the plan)
- New papers surfaced by the weekly research update
