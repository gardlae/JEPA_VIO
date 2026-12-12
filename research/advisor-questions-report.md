# World models for aerial navigation: answers to the advisor's four questions

Dec 12, 2026 · @Gard

## Summary

JEPA world models already fly drones for local obstacle avoidance, but all of them take the vehicle's state from outside the model. Teaching the latent to localize itself is the most open and most useful problem for this project.

| Advisor's question | State of the field | Biggest open problem | Where Gard fits |
| --- | --- | --- | --- |
| 1. World models for aerial navigation | Local: SkyJEPA, MAD and Dreamer-style depth models fly real drones zero-shot from sim. Global: goal-image, language and exploration world models exist, all on ground robots or in Habitat. | Aerial world models consume an external state estimate; no aerial goal-directed JEPA yet | Make AvoidJEPA self-locating, then reuse its latent for goal images |
| 2. Training JEPAs for egocentric navigation | Isotropic Gaussian via SIGReg (LeJEPA, LeWM) is the current answer for the marginal; what is kept depends on prediction targets (PokeWorld) | Latents can ignore the agent's own actions (Keeping JEPA Plannable); isotropy versus SE(3) structure | SIGReg plus ego-motion and depth targets plus inverse dynamics, with probes showing what is kept |
| 3. Data collection | Sim-only training transfers for geometric inputs; frozen pretrained encoders cut real data to hours (V-JEPA 2-AC: under 62 h); reward-free data suffices (PLDM) | RGB sim-to-real gap, IMU realism, revisit coverage for recall | GenesisSim for depth, IMU and dynamics; frozen RGB encoder; real flights for evaluation only |
| 4. Injecting localization | Learned VIO, emergent maps from prediction, equivariant action latents, latent place recall, scene heads, and a latent factor graph (J-LAW), each separately | No predictive RGB-D-IMU latent that both dead-reckons and recalls; no benchmark against learned VIO | Combine prediction-driven dead reckoning with latent recall and benchmark it against learned VIO |

How evidence was handled: each paper cited with a link was checked against its arXiv abstract or paper page on 2026-12-12. Claims taken from memory are labelled as such. The references at the end list the status of each.

## 1. How world models help aerial navigation

World models already fly drones for local reactive control, but every aerial result so far leans on an external state estimate, and all of the global, goal-directed results come from ground robots or simulators. Closing those two gaps is where the field is open.

### Local reactive navigation: the state of the field

- **SkyJEPA** pairs a JEPA latent dynamics model with a physics-inspired prober that maps frozen latents to interpretable physical states, and plans with a sampling-based optimal controller that runs on embedded hardware. It reports accurate open-loop prediction, zero-shot sim-to-real transfer and outdoor closed-loop flight ([Rao et al. 2026](https://arxiv.org/abs/2606.23444)). Its encoders take a window of estimated full-state vectors and the four motor forces, not images; the prober outputs residual accelerations that a kinematic integrator turns into position, velocity and attitude, and MPPI tracks reference states through it (\[paper text\](https://arxiv.org/html/2606.23444)). So it does not plan on a raw latent distance, and it consumes a state estimate rather than producing one.
- **MAD** (Mapping-Aware Dreamer) learns recurrent latent dynamics that reconstruct robocentric occupancy and visibility grids plus proprioceptive state instead of images. It flew a RealSense D435i quadrotor at 5.05 m/s through a real forest and 9.66 m/s in simulation, and beat vision-only baselines ([Zhang et al. 2026](https://arxiv.org/abs/2606.04534)). Choosing geometry as the reconstruction target was what made it work.
- **Flying on Imagination** trains DreamerV3-style depth world models and transfers them to a real quadrotor without fine-tuning. On a 24.7 m mission, 66% of flight time and 76% of distance ran on 5-second sensor-free imagination windows; only the policy trained on a single fixed layout failed under a corridor and obstacle-type shift ([Zanatta et al. 2026](https://arxiv.org/abs/2606.05015)). The model can carry the vehicle through short sensor dropouts, which is exactly what an implicit state estimator must do.
- **Latent safety filters** run Hamilton-Jacobi reachability inside a world model's latent space and treat constraints as a latent classifier, so a filter can veto any policy's unsafe actions ([Nakamura et al. 2025](https://arxiv.org/abs/2502.00935)). It was shown on a manipulator, not a drone, but it is the clearest template for a safety layer on top of a latent planner.

### Global navigation and embodied reasoning: the state of the field

- **Goal images.** Navigation World Models plan by imagining futures with a 1B-parameter diffusion transformer trained on egocentric human and robot video ([Bar et al. 2025](https://arxiv.org/abs/2412.03572)). A cheaper latent alternative uses cosine distance to the goal embedding over a frozen DINO-family encoder, adds a Monotone Cost Ranking loss, and beats NWM, DINO-WM and NoMaD on the GNM data with 2.7x lower orientation error than same-encoder DINO-WM ([Chahe et al. 2026](https://arxiv.org/abs/2608.09073)).
- **Long horizons.** H-JEPA stacks action-conditioned JEPAs, each predicting further ahead, and plans top-down with each level's prediction as the next level's subgoal. Visual AntMaze success rises from 18% to 73% with less planner compute ([Zhang et al. 2026](https://arxiv.org/abs/2610.06805)). This is the concrete form of the hierarchical JEPA and Mode-2 planning in LeCun's position paper ([LeCun 2022](https://openreview.net/forum?id=BZ5a1r-kVsf)).
- **Language.** PiJEPA fine-tunes an Octo policy on a frozen DINOv2 or V-JEPA 2 encoder and uses its action distribution to warm-start MPPI over a JEPA world model, beating both the policy alone and unguided planning on real-world language navigation ([Chahe & Zhou 2026](https://arxiv.org/abs/2603.25981)).
- **Exploration and object search.** GLAM predicts future map tokens and waypoint latents JEPA-style, conditioned on a goal and the robot's current pose, and beats a reproduced BSC-Nav on HM3D ObjectNav in Habitat ([Ieong et al. 2026](https://arxiv.org/abs/2609.14561)).

### Biggest open problems

1. **The state estimate is still outside the model.** SkyJEPA's encoder takes estimated full-state vectors as input, MAD models proprioceptive state, and GLAM takes the robot's pose as an input. None of the verified aerial papers says how the model would behave if the classical estimator were removed. That dependency is the gap the project targets.
2. **Global JEPA navigation has not left the ground.** Every goal-image, language and exploration result above is a wheeled robot, a legged robot or Habitat. Nobody has shown goal-image or instruction following for a quadrotor with a JEPA world model, where 6-DoF motion, fast dynamics and motion blur make the latent harder to keep stable.
3. **Latent distance is a poor cost.** Chahe et al. needed an extra ranking loss to make cosine cost monotone, and SkyJEPA sidesteps the issue by planning on probed physical state. The project's own observation that the latent is too noisy for a control cost is the same finding.
4. **Horizon and compute.** Sampling-based planning on board must run at control rate. H-JEPA shows hierarchy cuts planner compute, but at the price of training several levels.

### Where Gard can make progress

The local-reactive story (SkyJEPA, AvoidJEPA) is the lab's strength, so the open contribution is to make it self-locating: a world model that flies obstacle avoidance without VIO, then reuses the same latent for goal-image navigation. That turns problem 1 into the paper and sets up problem 2 as the follow-up, which matches steps 1 and 2 of the plan.

## 2. Training JEPAs for egocentric navigation

The current best answer to "what distribution" is an isotropic Gaussian, enforced by a single regularizer, and the best answer to "what to keep" is: whatever you make the model predict. For navigation that means the latent must be forced to respond to the vehicle's own motion, or planning fails even when the latent looks healthy.

### What distribution the latent should assume

- **Isotropic Gaussian.** LeJEPA identifies the isotropic Gaussian as the embedding distribution that minimizes downstream prediction risk, and enforces it with Sketched Isotropic Gaussian Regularization (SIGReg): one trade-off hyperparameter, linear cost, no stop-gradient or teacher-student tricks ([Balestriero & LeCun 2025](https://arxiv.org/abs/2511.08544)).
- **It works for world models from pixels.** LeWorldModel trains end to end with just two terms, next-embedding prediction and a Gaussian regularizer on the embeddings. About 15M parameters train on one GPU in hours, plan up to 48x faster than foundation-model world models, and the latent encodes physical quantities ([Maes et al. 2026](https://arxiv.org/abs/2603.19312)).
- **The older alternative** is VICReg's variance and covariance terms, which prevent collapse but do not target a specific distribution ([Bardes et al. 2022](https://arxiv.org/abs/2105.04906)).
- **Dimension is a real trade-off.** A generalization theory for JEPA world models links pretraining error to planning regret and finds an approximation-versus-sample-error trade-off governed by latent dimension; combining features from several depths improved planning ([Cui et al. 2026](https://arxiv.org/abs/2606.27014)).

The catch for navigation: a Gaussian marginal maximizes information in general, but says nothing about which information. That is decided by the next two points.

### What the latent should keep and reject

- **It keeps what it is asked to predict.** In PokeWorld, contact stiffness became decodable only when touch was a prediction target, not when it was only an input, and longer horizons improved position and velocity estimates over one-step prediction. The same pattern held on the RH20T real-robot data ([Tan et al. 2026](https://arxiv.org/abs/2607.27017)).
- **It can ignore the agent's own actions, and that kills planning.** A LeWM model that solves PushT succeeds on under 1% of SLIM trials because its latent barely responds to actions. A training-only inverse-dynamics loss lifts success from 0.003 to 0.35 ([Strohm et al. 2026](https://arxiv.org/abs/2610.03137)). An egocentric drone camera has the opposite problem (the whole frame moves) but the same lesson: action sensitivity has to be trained in, not hoped for.
- **Geometry of ego-motion already emerges.** SeeSE3 finds subspaces in self-supervised vision features where feature differences correlate with relative camera motion, readable by a linear adapter, and uses them to predict new-view features by vector arithmetic ([Chen et al. 2026](https://arxiv.org/abs/2607.14228)). seq-JEPA learns separate invariant and equivariant parts by conditioning on the actions between views, and does better on path integration ([Ghaemi et al. 2025](https://arxiv.org/abs/2505.03176)).
- **Design choices that matter in practice.** Terver et al.'s ablation picks a frozen DINOv2-S encoder for navigation, AdaLN with RoPE in the predictor, 2-step multistep rollout loss, proprioception as input, CEM planning and L2 cost; the combined recipe beats DINO-WM and V-JEPA 2-AC ([Terver et al. 2025](https://arxiv.org/abs/2512.24497)).

A practical keep list for a drone: ego-motion (rotation, translation, scale from depth), free space and obstacle geometry near the flight path, and a place signature stable enough to recognize revisits. A reject list: lighting, texture, sensor noise, and moving distractors. MAD's success with occupancy targets instead of images ([Zhang et al. 2026](https://arxiv.org/abs/2606.04534)) is evidence for keeping geometry and dropping appearance.

### Biggest open problems

1. **Isotropy versus structure.** SIGReg spreads information evenly over dimensions, while localization wants an explicitly structured subspace (SE(3)-like, per SeeSE3). Nobody has shown how the two coexist in one latent.
2. **Action sensitivity for egocentric motion.** The inverse-dynamics fix was shown for pushing; it is untested for 6-DoF camera motion with an IMU in the loop.
3. **A cost that is smooth in the latent.** Even a well-spread latent is not a good planning metric without extra losses (Chahe et al. 2026, Section 1).

### Where Gard can make progress

Train the fused latent with SIGReg for spread, but make ego-motion and depth explicit prediction targets and add an inverse-dynamics head on the IMU and command signals. Then test, with linear probes, which of pose, velocity and free space are decodable. That is a direct, publishable answer to the advisor's "what to keep" question for the drone setting.

## 3. Collecting data to train these models

The evidence favours a three-part recipe: a frozen pretrained encoder for appearance, randomized simulation for dynamics and ground truth, and a small amount of unlabeled real flight to close the gap. Reward-free, imperfect data is enough for the planning side.

### The state of the field

- **Simulation transfers for drones when the input is geometric.** Loquercio et al. flew forests, snow and collapsed buildings at high speed with a policy trained only in simulation, using a privileged expert and simulated sensor noise ([Loquercio et al. 2021](https://arxiv.org/abs/2110.05113)). MAD trained entirely in the DiffAero simulator and flew a real forest ([Zhang et al. 2026](https://arxiv.org/abs/2606.04534)). SkyJEPA uses an automated simulated data pipeline to avoid costly and unsafe real collection and transfers zero-shot ([Rao et al. 2026](https://arxiv.org/abs/2606.23444)).
- **How you randomize matters more than how much.** In Flying on Imagination, policies trained on several layout regimes all survived a real corridor and obstacle-type shift except the one trained on a single fixed layout ([Zanatta et al. 2026](https://arxiv.org/abs/2606.05015)).
- **Pretrained encoders cut real-data needs sharply.** V-JEPA 2 pretrains on over a million hours of internet video, then learns an action-conditioned world model from under 62 hours of unlabeled DROID robot video ([Assran et al. 2025](https://arxiv.org/abs/2506.09985)). DINO-WM plans zero-shot on frozen DINOv2 patch features learned from offline trajectories ([Zhou et al. 2025](https://arxiv.org/abs/2411.04983)). Frozen DINO features also underpin the best current goal-image navigation world model ([Chahe et al. 2026](https://arxiv.org/abs/2608.09073)) and place recognition that works across aerial, underwater and subterranean scenes without retraining ([Keetha et al. 2023](https://arxiv.org/abs/2308.00688)).
- **Data quality can be low.** PLDM shows a JEPA latent dynamics model planner copes with suboptimal, reward-free offline data, needs less of it than model-free RL, and generalizes better to unseen layouts ([Sobal et al. 2025](https://arxiv.org/abs/2502.14819)).
- **Small multimodal datasets can suffice.** AquaJEPA trains a camera, sonar and proprioception JEPA from scratch on one hour of action-labelled data, and its robust variant more than halves prediction error during camera and DVL blackouts ([Gazzaev et al. 2026](https://arxiv.org/abs/2607.29393)).
- **The planned simulator has the sensors.** Genesis ships depth camera and IMU sensor examples, three rendering paths (an in-house renderer, a ray tracer and a rasterizer) and a drone hover example ([Genesis repository](https://github.com/Genesis-Embodied-AI/Genesis)). It does not publish speed benchmarks on that page, so throughput for RGB-D plus IMU rollouts should be measured before committing.

### Biggest open problems

1. **The RGB sim-to-real gap.** The drone transfer successes above use depth, occupancy or state. RGB appearance is where simulation is weakest, which argues for a frozen pretrained RGB encoder rather than one trained on rendered images.
2. **IMU realism.** Simulated IMUs rarely model bias drift, vibration and timing jitter. A model that uses the IMU to localize will learn whatever noise model the simulator has.
3. **Labels for localization.** Simulation gives exact poses for free, which tempts direct supervision. Real flights do not, so the method should need poses only for evaluation or for a small calibration set.
4. **Coverage for recall.** Recall-based localization in a known environment needs data that revisits places from many headings and heights, which random exploration does not guarantee.

### Where Gard can make progress

Use GenesisSim for depth, IMU and dynamics with heavy randomization of layouts, IMU noise and bias; put a frozen DINOv2 or V-JEPA 2 encoder on RGB; train the predictor and fuser on reward-free trajectories, PLDM-style. Hold out real RealSense flights for evaluation only. A clean ablation of which modality's encoder must be trained versus frozen is a small, useful contribution on its own.

## 4. Injecting localization into the representation

Localization enters a predictive latent in two ways that the literature treats separately: dead reckoning, where ego-motion is a prediction target so the latent integrates motion, and recall, where stored latents correct drift on revisits. Each half has strong evidence; nobody has put both into one RGB, depth and IMU latent that a planner flies on. In my searches (December 2026) I found no paper that does, which confirms the earlier finding rather than assumes it.

### Route A: learned VIO, which regresses pose directly

- **Fusion learned end to end.** VINet fuses camera and IMU at the feature level and beats classical methods when calibration or synchronization is off ([Clark et al. 2017](https://arxiv.org/abs/1701.08376)). DeepVIO fuses optical flow with an LSTM IMU preintegration network, self-supervised from stereo geometry, on KITTI and EuRoC ([Han et al. 2019](https://arxiv.org/abs/1906.11435)). Selective fusion learns masks that down-weight corrupted streams, tested on driving, MAV and handheld data ([Chen et al. 2019](https://arxiv.org/abs/1903.01534)).
- **The IMU alone carries a lot for drones.** A learned displacement network inside an EKF beats velocity integration ([Liu et al. 2020](https://arxiv.org/abs/2007.01867)). For racing drones, an IMU filter plus a learned thrust module beats filter- and optimization-based VIO ([Cioffi et al. 2023](https://arxiv.org/abs/2210.15287)). AirIO shows that keeping IMU data in the body frame improves UAV accuracy by 66.7% on average, and encoding attitude adds 23.8% ([Qiu et al. 2025](https://arxiv.org/abs/2501.15659)).
- **Limit for this project.** These output a pose, not a predictive state. They are the baseline to beat and the source of useful tricks (body-frame IMU, learned uncertainty, sensor masking), not the method.

### Route B: localization that emerges from prediction

- An agent trained only to predict its next image builds a latent whose units tile space and reflect real distances, and can locate itself relative to landmarks ([Gornet & Thomson 2024](https://arxiv.org/abs/2308.10913)).
- Blind agents that sense only egomotion reach about 95% PointGoal success and grow map-like memories over about 1,000 steps ([Wijmans et al. 2023](https://arxiv.org/abs/2301.13261)).
- Self-supervised vision features already contain subspaces where feature differences track relative camera motion ([Chen et al. 2026](https://arxiv.org/abs/2607.14228)).
- The catch: what emerges depends on the targets. Stiffness was decodable only when predicted, and longer horizons improved position and velocity ([Tan et al. 2026](https://arxiv.org/abs/2607.27017)). Emergence is real but must be forced by the objective.

### Route C: structure the latent around ego-motion

- seq-JEPA conditions its predictor on the actions between views and learns an equivariant part that helps path integration ([Ghaemi et al. 2025](https://arxiv.org/abs/2505.03176)).
- Latent Transform Attention represents latent camera actions as orthogonal matrices, so they compose consistently across views, and is competitive with conditioning on estimated SE(3) poses ([Jeong et al. 2026](https://arxiv.org/abs/2612.15909)).
- For a drone, IMU and motor commands are the natural "action". Making the predictor equivariant to integrated IMU motion is the most direct way to put dead reckoning into the latent.

### Route D: recall against stored latents

- LatentSLAM replaces RatSLAM's hand-made view templates with a learned 32-dimensional latent from camera, radar and lidar; camera plus radar fusion collapsed maps less on long runs, and maps were about 2 MB versus over 850 MB for RTAB-Map ([Çatal et al. 2021](https://arxiv.org/abs/2105.03265)).
- Off-the-shelf self-supervised features give place recognition across aerial, underwater and subterranean scenes without retraining ([Keetha et al. 2023](https://arxiv.org/abs/2308.00688)).
- This is the "recall-based localization in a known environment" of the plan. Neither paper is predictive, so recall here corrects drift but cannot plan.

### Route E: scene-specific pose regression

- MapNet adds visual odometry and GPS constraints as losses and can update its map from unlabeled video ([Brahmbhatt et al. 2018](https://arxiv.org/abs/1712.03342)). ACE splits a scene-agnostic backbone from a scene-specific head and trains a relocalizer in under 5 minutes ([Brachmann et al. 2023](https://arxiv.org/abs/2305.14059)).
- A known caveat, cited from memory and not re-checked here: absolute pose regressors tend to behave like image retrieval rather than geometry (Sattler et al., CVPR 2019). A small scene head on a frozen latent is cheap, but should be judged against retrieval.

### Route F: couple latents and poses in one estimator

- J-LAW puts metric poses, latent world states and latent landmark embeddings in one factor graph with six factor types, including latent loop closure. A pose-conditioned encoder and a coupling decoder link the two sides. On WildGS, factor-graph correction cut latent RMSE from 0.3050 to 0.0873; pose-only drift grew 38% from horizon 48 to 512 versus 11% for J-LAW; true loop closures cut loop error by up to 98% ([Cao & Chen 2026](https://www.emergentmind.com/papers/2606.28712)).
- Its stated future work is exactly this project's gap: end-to-end training, non-vision modalities, and online inference for real deployment. Its encoder also takes metric pose as input, so it does not remove the estimator.

### Route G: multimodal predictive state with sensor dropout

- AquaJEPA fuses camera, sonar and proprioception conditioned on thruster commands, trained on one hour of data. It beats state-only control by 12.5 points of success, and its robust variant more than halves prediction error during camera and DVL blackouts ([Gazzaev et al. 2026](https://arxiv.org/abs/2607.29393)). This is the nearest working analogue of "the fuser is the state estimator", but underwater, without an IMU, and with proprioception still given.

### Biggest open problems

1. **Observability inside a latent.** Monocular RGB lacks scale, the IMU has drifting biases, and depth is short-range. Classical VIO models these explicitly; no JEPA paper shows the latent tracks scale, gravity direction or IMU bias.
2. **Drift without recall.** Open-loop latent rollouts drift (J-LAW's own numbers), so dead reckoning alone will not localize over minutes. A predictive model needs a recall path, and none of the recall systems above is predictive.
3. **No shared benchmark.** Nobody reports the trajectory error of a probe on a JEPA latent against learned VIO on the same flights. Without it, "implicit localization" claims are not comparable.
4. **Uncertainty.** TLIO and AirIO output calibrated uncertainty; JEPA latents do not. A planner needs to know when the latent is lost.
5. **The cost.** If localization lives in a noisy latent, MPPI needs either a probed metric state (the SkyJEPA way) or a learned monotone latent cost (the Chahe et al. way). Which is better for a drone is untested.

### Where Gard can make progress

Combine Routes B, C and D in one model and benchmark it against Route A. Concretely: per-modality encoders (frozen RGB, trained depth, a body-frame IMU encoder following AirIO), a fuser whose output is the state, a predictor conditioned on IMU and commands with relative pose and depth as prediction targets, a training-only inverse-dynamics head, and a latent keyframe memory for recall in the known environment. A SkyJEPA-style prober reads metric state from the latent for the MPPI cost. The first claim to test is narrow and measurable: in GenesisSim, the fused latent's probed trajectory drifts no more than a learned VIO baseline, and recall bounds the drift on revisits.

## Where Gard can make progress

The strongest bet is a VIO-free AvoidJEPA: one fused RGB, depth and IMU latent that dead-reckons through prediction, relocalizes by recall, and feeds a metric prober that MPPI plans on. It answers question 4 directly, uses the lab's existing SkyJEPA and AvoidJEPA stack, and sets up goal-image navigation as the next paper.

### Three contributions, smallest first

| Contribution | Gap it closes | Evidence it builds on | Main risk |
| --- | --- | --- | --- |
| Benchmark: how much pose a fused JEPA latent holds, against learned VIO on the same simulated flights | No shared benchmark (Q4, problem 3) | PokeWorld probing, SeeSE3, AirIO, DeepVIO | Result may be negative; still publishable as an analysis |
| Method: predictive latent with IMU-conditioned prediction, ego-motion targets and latent recall | Drift without recall; nothing fuses all three sensors (Q4, problems 1 and 2) | seq-JEPA, Keeping JEPA Plannable, LatentSLAM, J-LAW, AquaJEPA | Scale and IMU bias may not be observable in the latent |
| Closed loop: AvoidJEPA flying without an external state estimate, including sensor dropouts | State still outside the model (Q1, problem 1) | SkyJEPA, MAD, Flying on Imagination | Sim IMU realism; Genesis render speed |

### Staged plan with a go or no-go at each stage

1. **Data and baselines in GenesisSim.** Randomized layouts, simulated RealSense RGB and depth, an IMU with noise and bias, reward-free trajectories that revisit places. Run a classical VIO and a learned VIO baseline on the same flights. Gate: baselines reach sensible trajectory error, and rollout throughput is measured.
2. **Dead reckoning in the latent.** Train the fused JEPA with SIGReg, an IMU- and command-conditioned predictor, relative pose and depth as targets, and a training-only inverse-dynamics head. Ablate frozen versus trained RGB encoder, and IMU as action versus observation versus target. Gate: a linear probe's drift over 30 to 60 seconds is within reach of learned VIO.
3. **Recall in a known environment.** Add a latent keyframe memory and match against it, comparing with AnyLoc-style retrieval and a scene-specific ACE head. Gate: drift stays bounded on revisits.
4. **Closed loop.** MPPI on the probed metric state, compared with a monotone latent cost. Add camera and depth dropouts. Gate: obstacle-avoidance success close to AvoidJEPA with ground-truth state.
5. **Goal-image navigation.** Reuse the latent with a goal embedding, following the monotone-cost recipe, as the bridge to step 2 of the plan.

Two questions worth settling with the advisor early: whether the prober may be trained with simulated poses (cheap, but it reintroduces supervision), and which VIO baseline the lab considers the bar.

## References

Checked means the abstract or paper page was read on 2026-12-12. From memory means it was not re-checked here.

| Paper | Used in | Status |
| --- | --- | --- |
| [LeCun 2022, A Path Towards Autonomous Machine Intelligence](https://openreview.net/forum?id=BZ5a1r-kVsf) | Q1 | From memory (OpenReview page did not load) |
| [Rao et al. 2026, SkyJEPA](https://arxiv.org/abs/2606.23444) | Q1, Q3 | Checked, including method section |
| [Maes et al. 2026, LeWorldModel](https://arxiv.org/abs/2603.19312) | Q2 | Checked |
| [Zhang et al. 2026, H-JEPA](https://arxiv.org/abs/2610.06805) | Q1 | Checked |
| [Terver et al. 2025, What Drives Success in Physical Planning with JEPA-WMs](https://arxiv.org/abs/2512.24497) | Q2 | Checked (abstract and design-choice table) |
| [Balestriero & LeCun 2025, LeJEPA](https://arxiv.org/abs/2511.08544) | Q2 | Checked |
| [Bardes et al. 2022, VICReg](https://arxiv.org/abs/2105.04906) | Q2 | From memory |
| [Cui et al. 2026, Generalization Theory for JEPA World Models](https://arxiv.org/abs/2606.27014) | Q2 | Checked |
| [Strohm et al. 2026, Keeping JEPA World Models Plannable](https://arxiv.org/abs/2610.03137) | Q2 | Checked |
| [Tan et al. 2026, What Can Latent World Models Know? (PokeWorld)](https://arxiv.org/abs/2607.27017) | Q2, Q4 | Checked |
| [Chen et al. 2026, SeeSE3](https://arxiv.org/abs/2607.14228) | Q2, Q4 | Checked |
| [Ghaemi et al. 2025, seq-JEPA](https://arxiv.org/abs/2505.03176) | Q2, Q4 | Checked |
| [Zhang et al. 2026, MAD](https://arxiv.org/abs/2606.04534) | Q1, Q2, Q3 | Checked |
| [Zanatta et al. 2026, Flying on Imagination](https://arxiv.org/abs/2606.05015) | Q1, Q3 | Checked |
| [Nakamura et al. 2025, Latent Safety Filters](https://arxiv.org/abs/2502.00935) | Q1 | Checked |
| [Bar et al. 2025, Navigation World Models](https://arxiv.org/abs/2412.03572) | Q1 | Checked |
| [Chahe et al. 2026, Monotone Planning Costs for Image-Goal Navigation](https://arxiv.org/abs/2608.09073) | Q1, Q3 | Checked |
| [Chahe & Zhou 2026, PiJEPA](https://arxiv.org/abs/2603.25981) | Q1 | Checked |
| [Ieong et al. 2026, GLAM](https://arxiv.org/abs/2609.14561) | Q1 | Checked |
| [Assran et al. 2025, V-JEPA 2](https://arxiv.org/abs/2506.09985) | Q3 | Checked |
| [Zhou et al. 2025, DINO-WM](https://arxiv.org/abs/2411.04983) | Q3 | Checked |
| [Sobal et al. 2025, PLDM](https://arxiv.org/abs/2502.14819) | Q3 | Checked |
| [Loquercio et al. 2021, Learning High-Speed Flight in the Wild](https://arxiv.org/abs/2110.05113) | Q3 | Checked |
| [Keetha et al. 2023, AnyLoc](https://arxiv.org/abs/2308.00688) | Q3, Q4 | Checked |
| [Gazzaev et al. 2026, AquaJEPA](https://arxiv.org/abs/2607.29393) | Q3, Q4 | Checked |
| [Genesis simulator](https://github.com/Genesis-Embodied-AI/Genesis) | Q3 | Checked (repository page) |
| [Clark et al. 2017, VINet](https://arxiv.org/abs/1701.08376) | Q4 | Checked |
| [Han et al. 2019, DeepVIO](https://arxiv.org/abs/1906.11435) | Q4 | Checked |
| [Chen et al. 2019, Selective Sensor Fusion](https://arxiv.org/abs/1903.01534) | Q4 | Checked |
| [Liu et al. 2020, TLIO](https://arxiv.org/abs/2007.01867) | Q4 | Checked |
| [Cioffi et al. 2023, Learned Inertial Odometry for Drone Racing](https://arxiv.org/abs/2210.15287) | Q4 | Checked |
| [Qiu et al. 2025, AirIO](https://arxiv.org/abs/2501.15659) | Q4 | Checked |
| [Gornet & Thomson 2024, Mapping with Visual Predictive Coding](https://arxiv.org/abs/2308.10913) | Q4 | Checked |
| [Wijmans et al. 2023, Emergence of Maps in Blind Agents](https://arxiv.org/abs/2301.13261) | Q4 | Checked |
| [Jeong et al. 2026, Latent Transform Attention](https://arxiv.org/abs/2612.15909) | Q4 | Checked |
| [Çatal et al. 2021, LatentSLAM](https://arxiv.org/abs/2105.03265) | Q4 | Checked (full text) |
| [Brahmbhatt et al. 2018, MapNet](https://arxiv.org/abs/1712.03342) | Q4 | Checked |
| [Brachmann et al. 2023, ACE](https://arxiv.org/abs/2305.14059) | Q4 | Checked |
| Sattler et al. 2019, Understanding the Limitations of CNN-based Absolute Camera Pose Regression (CVPR) | Q4 | From memory |
| [Cao & Chen 2026, J-LAW](https://www.emergentmind.com/papers/2606.28712) | Q4 | Checked via a paper summary page; arXiv 2606.28712 did not load |
