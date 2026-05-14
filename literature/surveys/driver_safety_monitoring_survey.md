# 驾驶员驾驶安全监控相关研究综述（2025-2026）

> 检索时间：2026-05-13
> 关键词：Driver Monitoring System (DMS)、Driver Drowsiness Detection、Driver Distraction Detection、Driver Behavior Analysis、Fatigue Detection、Gaze Estimation

---

## 一、学术论文

### 2026 年

#### 1. 个性化阈值 + CNN 的疲劳驾驶检测

- **标题：** Improving Driver Drowsiness Detection via Personalized EAR/MAR Thresholds and CNN-Based Classification
- **作者：** Gökdeniz Ersoy, Mehmet Alper Tatar, Eray Tonbul, Serap Kırbız
- **时间：** 2026-04
- **链接：** https://arxiv.org/abs/2604.22479
- **详细笔记：** [2026/01_个性化阈值CNN疲劳驾驶检测.md](2026/01_个性化阈值CNN疲劳驾驶检测.md)
- **摘要：** 提出个性化疲劳检测系统，结合驾驶员个人标定的眼睛纵横比（EAR）和嘴部纵横比（MAR）阈值与 CNN 模型，监测眼睑运动、头部姿态和打哈欠行为。个性化阈值标定相比固定阈值提升 2-3% 准确率，眼睛状态检测准确率 99.1%，打哈欠检测准确率 98.8%。
- **核心方法：** CNN、EAR/MAR 指标、个性化标定

---

#### 2. 多模态 DMS 的伦理设计框架

- **标题：** From Review to Design: Ethical Multimodal Driver Monitoring Systems
- **作者：** Bilal Khan, Waseem Shariff, Rory Coyne, Muhammad Ali Farooq, Peter Corcoran
- **时间：** 2026-05
- **链接：** https://arxiv.org/abs/2605.06439
- **详细笔记：** [2026/02_多模态DMS伦理设计框架.md](2026/02_多模态DMS伦理设计框架.md)
- **摘要：** 审视自动驾驶车辆中多模态 DMS 部署的伦理与法律挑战，提出模块化伦理设计框架，涵盖知情同意机制、公平感知模型开发、透明度与可解释性工具，面向 OEM 合规需求。
- **核心方法：** 多模态 DMS、伦理 AI 设计、可解释性

---

#### 3. 两阶段 Transformer 驾驶员分心行为时序定位

- **标题：** A Two-stage Transformer Framework for Temporal Localization of Distracted Driver Behaviors
- **作者：** Gia-Bao Doan, Nam-Khoa Huynh, Minh-Nhat-Huy Ho et al.
- **时间：** 2026-03
- **链接：** https://arxiv.org/abs/2603.21048
- **详细笔记：** [2026/03_两阶段Transformer驾驶员分心行为时序定位.md](2026/03_两阶段Transformer驾驶员分心行为时序定位.md)
- **摘要：** 针对车舱视频开发危险驾驶行为时序动作定位方法，使用 VideoMAE 特征提取结合多尺度时序分析，峰值 mAP 达 92.67%，精准定位分心事件发生的时间段。
- **核心方法：** VideoMAE、两阶段 Transformer、时序动作定位

---

#### 4. InCaRPose：车内相机相对位姿估计

- **标题：** InCaRPose: In-Cabin Relative Camera Pose Estimation Model and Dataset
- **作者：** Felix Stillger, Lukas Hahn, Frederik Hasecke, Tobias Meisen
- **时间：** 2026-04
- **链接：** https://arxiv.org/abs/2604.03814
- **代码仓库：** https://github.com/felixstillger/InCaRPose
- **详细笔记：** [2026/04_InCaRPose车内相机相对位姿估计.md](2026/04_InCaRPose车内相机相对位姿估计.md)
- **摘要：** 提出基于 Transformer 的车内鱼眼相机相对位姿估计架构，发布新基准数据集，使用合成数据训练，适用于 DMS 摄像头装配标定场景。
- **核心方法：** Transformer、合成数据、鱼眼相机标定

---

### 2025 年

#### 5. EEG-based 驾驶员瞌睡与认知负荷分析

- **标题：** Modified TSception for Analyzing Driver Drowsiness and Mental Workload from EEG
- **作者：** Gourav Siddhad, Anurag Singh, Rajkumar Saini, Partha Pratim Roy
- **时间：** 2025-12
- **链接：** https://arxiv.org/abs/2512.21747
- **详细笔记：** [2025/05_EEG驾驶员瞌睡与认知负荷分析.md](2025/05_EEG驾驶员瞌睡与认知负荷分析.md)
- **摘要：** 提出改进 TSception 神经网络架构，用于 EEG 驾驶员瞌睡与认知负荷分析，引入层次化时序细化模块，在 SEED-VIG 数据集上准确率 83.46%，置信区间从 0.36 降至 0.24。
- **核心方法：** EEG、TSception、时序细化、SEED-VIG 数据集

---

#### 6. YawDD+：帧级打哈欠标注与检测

- **标题：** YawDD+: Frame-level Annotations for Accurate Yawn Prediction
- **作者：** Ahmed Mujtaba, Gleb Radchenko, Marc Masana, Radu Prodan
- **时间：** 2025-12
- **链接：** https://arxiv.org/abs/2512.11446
- **详细笔记：** [2025/06_YawDD+帧级打哈欠标注与检测.md](2025/06_YawDD+帧级打哈欠标注与检测.md)
- **摘要：** 针对 YawDD 数据集构建半自动帧级标注流水线，提升数据质量。使用 MNasNet 和 YOLOv11 训练后分类准确率达 99.34%，检测 mAP 95.69%，在 NVIDIA Jetson Nano 上推理速度 59.8 FPS。
- **核心方法：** YOLOv11、MNasNet、半自动标注、边缘部署

---

#### 7. 低成本边缘设备实时车内行为识别（17 类）

- **标题：** Real-Time In-Cabin Driver Behavior Recognition on Low-Cost Edge Hardware
- **作者：** Vesal Ahsani, Babak Hossein Khalaj, Hamed Shah-Mansouri
- **时间：** 2025-12
- **链接：** https://arxiv.org/abs/2512.22298
- **详细笔记：** [2025/07_低成本边缘设备实时车内行为识别.md](2025/07_低成本边缘设备实时车内行为识别.md)
- **摘要：** 提出单摄像头驾驶员行为监控系统，支持 17 类行为识别，在树莓派 5 上约 16 FPS，在 Coral Edge TPU 上约 25 FPS，适合低成本车载集成。
- **核心方法：** 边缘 AI、单摄像头、17 类行为识别、Coral Edge TPU

---

#### 8. MediaPipe + EAR 实时疲劳检测

- **标题：** A Real-Time Driver Drowsiness Detection System Using MediaPipe and Eye Aspect Ratio
- **作者：** Ashlesha G. Sawant, Shreyash S. Kamble, Raj S. Kanade et al.
- **时间：** 2025-11
- **链接：** https://arxiv.org/abs/2511.13618
- **详细笔记：** [2025/08_MediaPipe+EAR实时疲劳检测.md](2025/08_MediaPipe+EAR实时疲劳检测.md)
- **摘要：** 基于 MediaPipe Face Mesh（468 个面部关键点）和 EAR 方法的轻量级疲劳检测，无需专用硬件，设计用于 ADAS 集成。
- **核心方法：** MediaPipe、EAR、面部关键点、ADAS 集成

---

#### 9. 深度 CNN + OpenCV 实时疲劳检测

- **标题：** Real-Time Drivers' Drowsiness Detection and Analysis through Deep Learning
- **作者：** ANK Zaman, Prosenjit Chatterjee, Rajat Sharma
- **时间：** 2025-11
- **链接：** https://arxiv.org/abs/2511.12438
- **详细笔记：** [2025/09_深度CNN+OpenCV实时疲劳检测.md](2025/09_深度CNN+OpenCV实时疲劳检测.md)
- **摘要：** 使用深度 CNN 结合 OpenCV 进行实时面部分析，在 NTHU-DDD 数据集上分类准确率 99.6%，在 Yawn-Eye-Dataset 上 97%，可作为生产级疲劳检测基线。
- **核心方法：** 深度 CNN、OpenCV、NTHU-DDD 数据集

---

#### 10. 跨视角跨模态无监督域适应 DMS

- **标题：** Cross-View Cross-Modal Unsupervised Domain Adaptation for Driver Monitoring System
- **作者：** Aditi Bhalla, Christian Hellert, Enkelejda Kasneci
- **时间：** 2025-11
- **链接：** https://arxiv.org/abs/2511.12196
- **详细笔记：** [2025/10_跨视角跨模态无监督域适应DMS.md](2025/10_跨视角跨模态无监督域适应DMS.md)
- **摘要：** 解决 DMS 部署中摄像头视角变化和传感器域偏移两大挑战，两阶段框架使用对比学习和信息瓶颈损失，结合 Video Swin/MViT Transformer，在 Drive&Act 数据集上 top-1 准确率比监督基线提升近 50%。
- **核心方法：** 无监督域适应、Video Swin、MViT、对比学习、Drive&Act 数据集

---

#### 11. LiteFat：轻量化时空图神经网络疲劳检测

- **标题：** LiteFat: Lightweight Spatio-Temporal Graph Learning for Real-Time Driver Fatigue Detection
- **作者：** Jing Ren, Suyu Ma, Hong Jia, Xiwei Xu, Ivan Lee, Haytham Fayek, Xiaodong Li, Feng Xia
- **时间：** 2025-07
- **链接：** https://arxiv.org/abs/2507.21756
- **详细笔记：** [2025/11_LiteFat轻量化时空图神经网络疲劳检测.md](2025/11_LiteFat轻量化时空图神经网络疲劳检测.md)
- **摘要：** 提出轻量化时空图神经网络用于嵌入式疲劳检测，将视频帧中面部关键点转化为图结构，在保持竞争性准确率的同时显著降低计算复杂度和推理延迟。
- **核心方法：** 时空 GNN、面部关键点图、轻量化设计

---

#### 12. 自然驾驶场景因果推理行为识别

- **标题：** Spatial-Temporal Perception with Causal Inference for Naturalistic Driving Action Recognition
- **作者：** Qing Chang, Wei Dai, Zhihao Shuai, Limin Yu, Yutao Yue
- **时间：** 2025-03
- **链接：** https://arxiv.org/abs/2503.04078
- **详细笔记：** [2025/12_自然驾驶场景因果推理行为识别.md](2025/12_自然驾驶场景因果推理行为识别.md)
- **摘要：** 提出结合时序建模、关键对象空间关系和因果解码器的架构，用于真实驾驶视频中的车内行为识别，在驾驶员分心检测基准上达到 SOTA。
- **核心方法：** 因果推理、时空建模、RGB 视频

---

#### 13. 基于车辆动力学的疲劳检测（无摄像头）

- **标题：** Comparison of Lightweight Methods for Vehicle Dynamics-Based Driver Drowsiness Detection
- **作者：** Yutaro Nakagama, Daisuke Ishii, Kazuki Yoshizoe
- **时间：** 2025-06
- **链接：** https://arxiv.org/abs/2506.07014
- **详细笔记：** [2025/13_基于车辆动力学的疲劳检测.md](2025/13_基于车辆动力学的疲劳检测.md)
- **摘要：** 纯粹基于车辆动力学信号（方向盘转角、车道偏移）而非摄像头进行疲劳检测，随机森林方法准确率 88%，并修正了先前研究中的数据泄露问题，可作无摄像头备选方案。
- **核心方法：** 随机森林、车辆动力学信号、非侵入式检测

---

#### 14. DHECA-SuperGaze：双头眼交叉注意力视线估计

- **标题：** DHECA-SuperGaze: Dual Head-Eye Cross-Attention and Super-Resolution for Unconstrained Gaze Estimation
- **作者：** Franko Šikić, Donik Vršnak, Sven Lončarić
- **时间：** 2025-05
- **链接：** https://arxiv.org/abs/2505.08426
- **详细笔记：** [2025/14_DHECA-SuperGaze双头眼交叉注意力视线估计.md](2025/14_DHECA-SuperGaze双头眼交叉注意力视线估计.md)
- **摘要：** 针对非受控环境（适用于驾驶员注意力监控）的视线估计，结合超分辨率与双头眼交叉注意力模块，在标准基准上角误差降低 0.48-2.95°，跨数据集泛化性强。发表于 Neural Computing & Applications (2026)。
- **核心方法：** 交叉注意力、超分辨率、视线估计、Gaze360 数据集

---

#### 15. SecureGaze：视线估计后门攻击防御

- **标题：** SecureGaze: Defending Gaze Estimation Against Backdoor Attacks
- **作者：** Lingyu Du, Yupei Liu, Jinyuan Jia, Guohao Lan
- **时间：** 2025-02
- **链接：** https://arxiv.org/abs/2502.20306
- **代码仓库：** https://github.com/LingyuDu/SecureGaze
- **详细笔记：** [2025/15_SecureGaze视线估计后门攻击防御.md](2025/15_SecureGaze视线估计后门攻击防御.md)
- **摘要：** 首个针对驾驶员注意力监控用视线估计系统的后门攻击防御方法，通过逆向工程触发函数，优于 7 种基于分类的防御方法，面向生产级 DMS 安全加固。
- **核心方法：** 后门防御、视线估计安全性、逆向工程触发器

---

#### 16. MMTL-UniAD：辅助驾驶感知的多模态多任务统一学习框架

- **标题：** MMTL-UniAD: A Unified Framework for Multimodal and Multi-Task Learning in Assistive Driving Perception
- **作者：** Wenzhuo Liu, Wenshuo Wang, Yicheng Qiao, Qiannan Guo, Jiayin Zhu, Pengfei Li, Zilong Chen, Huiming Yang, Zhiwei Li, Lening Wang, Tiao Tan, Huaping Liu
- **时间：** 2025-04
- **链接：** https://arxiv.org/abs/2504.02264
- **代码仓库：** https://github.com/Wenzhuo-Liu/MMTL-UniAD
- **详细笔记：** [2025/16_MMTL-UniAD多模态多任务统一学习框架.md](2025/16_MMTL-UniAD多模态多任务统一学习框架.md)
- **摘要：** 提出统一多模态多任务学习框架 MMTL-UniAD，同时识别驾驶员行为、驾驶员情绪、车辆行为和交通场景四类任务。引入多轴区域注意力网络提取全局上下文敏感特征，双分支多模态嵌入自适应平衡任务共享与任务特定参数，在 AIDE 数据集上四个任务均超越 SOTA。
- **核心方法：** 多任务学习、多轴注意力、双分支嵌入、多模态融合

---

#### 17. TEM³-Learning：时间高效的多模态多任务辅助驾驶学习

- **标题：** TEM³-Learning: Time-Efficient Multimodal Multi-Task Learning for Advanced Assistive Driving
- **作者：** Wenzhuo Liu, Yicheng Qiao, Zhen Wang, Qiannan Guo, Zilong Chen, Meihua Zhou, Xinran Li, Letian Wang, Zhiwei Li, Huaping Liu, Wenshuo Wang
- **时间：** 2025-06
- **链接：** https://arxiv.org/abs/2506.18084
- **代码仓库：** https://github.com/Wenzhuo-Liu/TEM3-Learning
- **详细笔记：** [2025/17_TEM3-Learning时间高效多模态多任务辅助驾驶学习.md](2025/17_TEM3-Learning时间高效多模态多任务辅助驾驶学习.md)
- **摘要：** 提出时间高效的多模态多任务学习框架 TEM³-Learning，通过两阶段架构（MTS-Mamba 时序-空间特征提取 + MGMI 门控多模态特征集成）联合优化驾驶员情绪、驾驶员行为、交通场景和车辆行为四个识别任务。基于 Mamba 架构实现线性复杂度序列建模，模型参数少于 600 万，推理速度 142.32 FPS，四个任务均达 SOTA。
- **核心方法：** Mamba、门控多模态融合、前向-后向时序扫描、轻量化设计

---

#### 18. FMDNet：基于特征注意力嵌入的多模态融合驾驶行为分类网络

- **标题：** FMDNet: A Feature-Attention-Embedding-Based Multimodal Fusion Network for Driving Behavior Classification
- **时间：** 2025
- **链接：** 本地 PDF（无 arXiv 链接）
- **代码仓库：** https://github.com/Wenzhuo-Liu/FMDNet
- **详细笔记：** [2025/18_FMDNet基于特征注意力嵌入的多模态融合驾驶行为分类网络.md](2025/18_FMDNet基于特征注意力嵌入的多模态融合驾驶行为分类网络.md)
- **摘要：** 提出多模态融合网络 FMDNet，融合面部图像、生理信号（EEG/ECG/PPG）和车辆动力学数据三模态，通过特征注意力嵌入模块学习注意力感知表示，跨模态注意力动态加权融合，在基准数据集上准确率达 ~96.2%，超越先前 SOTA 1.7%+，模型 ~12.5M 参数、~23ms 推理。
- **核心方法：** 特征注意力嵌入、跨模态注意力融合、三模态融合、自注意力

---

## 二、GitHub 仓库

| # | 仓库 | 语言 | 最近更新 | 简介 |
|---|---|---|---|---|
| 1 | [akshaybahadur21/Drowsiness_Detection](https://github.com/akshaybahadur21/Drowsiness_Detection) | Python | 2025-06 | 经典面部分析疲劳检测，538 stars |
| 2 | [Arrowes/CEAM-YOLOv7](https://github.com/Arrowes/CEAM-YOLOv7) | Python | 2026-04 | 改进 YOLOv7（通道扩展 + 注意力机制）专用于驾驶员分心行为检测 |
| 3 | [Gagandeep-2003/driver-drowsiness-detection-system](https://github.com/Gagandeep-2003/driver-drowsiness-detection-system) | Python | 2025-10 | AI 视觉疲劳驾驶检测系统 |
| 4 | [Nobody-Zhang/huaweicloud_2023](https://github.com/Nobody-Zhang/huaweicloud_2023) | Python | 2026-03 | 华为云赛道疲劳驾驶检测实现（挑战杯第 18 届） |
| 5 | [ciglenecki/eeg-driver-fatigue-detection](https://github.com/ciglenecki/eeg-driver-fatigue-detection) | Python | 2026-02 | EEG 多熵融合驾驶员疲劳检测 |
| 6 | [haniszaim/ai-drowsiness-distraction-cnn-lstm-yolov8](https://github.com/haniszaim/ai-drowsiness-distraction-cnn-lstm-yolov8) | Python | 2026-02 | CNN-LSTM + YOLOv8 联合疲劳与分心检测 |
| 7 | [connected-wise/VisionSense](https://github.com/connected-wise/VisionSense) | C++ | 2026-04 | 基于 ROS2 的自动驾驶视觉系统，含驾驶员监控模块 |
| 8 | [UsamaMehdi/LLM-Driver-s-Drowsiness-Detection-Data-Capture-Model](https://github.com/UsamaMehdi/LLM-Driver-s-Drowsiness-Detection-Data-Capture-Model) | Python | 2025-07 | LLM 驱动的多模态疲劳检测（新颖思路） |
| 9 | [RatneshFlash/Research-Thesis-Driver-Distraction-Detection](https://github.com/RatneshFlash/Research-Thesis-Driver-Distraction-Detection) | Jupyter | 2025-08 | 基于知识蒸馏压缩 YOLO 架构，面向边缘设备的分心检测 |
| 10 | [AwsAlsaedi/TinyML-Driver-Distraction-Detection-System-using-Arduino-Nicla-Vision](https://github.com/AwsAlsaedi/TinyML-Driver-Distraction-Detection-System-using-Arduino-Nicla-Vision) | Python | 2025-03 | TinyML 在 Arduino Nicla Vision 上的分心检测（手机使用、吸烟等） |

---

## 三、关键趋势总结

| 维度 | 详情 |
|---|---|
| **模型架构** | VideoMAE、Video Swin、ViT、轻量 GNN、CNN-LSTM 混合、YOLOv11 |
| **输入模态** | RGB/NIR 摄像头、EEG、方向盘/车道偏移信号、鱼眼相机 |
| **核心指标** | EAR（眼睛纵横比）、MAR（嘴部纵横比）、PERCLOS、视线区域分类 |
| **常用数据集** | NTHU-DDD、YawDD/YawDD+、Drive&Act、SEED-VIG、Gaze360、DMD |
| **边缘部署** | Jetson Nano、树莓派 5、Coral Edge TPU、Arduino Nicla Vision、RKNN NPU |
| **当前热点** | 时序行为定位、跨摄像头域适应、LLM 集成、伦理/隐私 DMS、个性化阈值 |

---

## 四、头部追踪与头部姿态用于驾驶行为分析

> 检索时间：2026-05-14
> 结论：专门针对「驾驶员头部追踪」的独立论文较少，大多以头部姿态（Head Pose Estimation）作为多模态 DMS 的组成特征，与视线、疲劳、接管准备度等任务联合建模。以下按「驾驶场景专用」和「通用头部姿态方法（可迁移至驾驶）」分类整理。

---

### A. 驾驶场景专用论文

#### A1. Driver-Net：多摄像头融合评估驾驶员接管准备度

- **标题：** Driver-Net: Multi-Camera Fusion for Assessing Driver Take-Over Readiness in Automated Vehicles
- **作者：** Mahdi Rezaei, Mohsen Azarmi
- **时间：** 2025-07（更新于 2025-09）
- **链接：** https://arxiv.org/abs/2507.04139
- **详细笔记：** [2025/A1_Driver-Net多摄像头融合评估驾驶员接管准备度.md](2025/A1_Driver-Net多摄像头融合评估驾驶员接管准备度.md)
- **摘要：** 提出三摄像头深度学习框架，同步捕获驾驶员头部、双手和身体姿态，用于 SAE L3+ 自动驾驶接管准备度评估。双路径网络（Context Block + Feature Block）+ 跨模态融合，在利兹大学驾驶模拟器数据集上准确率 95.8%。
- **核心方法：** 三摄像头时空数据融合、双路径深度网络、跨模态融合

---

#### A2. 自然驾驶场景路口行为数据提取（含头部姿态分量）

- **标题：** Data Extraction and Processing Methods to Aid the Study of Driving Behaviors at Intersections in Naturalistic Driving
- **作者：** Shrinivas Pundlik, Seonggyu Choe et al.
- **时间：** 2025-04
- **链接：** https://arxiv.org/abs/2505.05487
- **详细笔记：** [2025/A2_自然驾驶场景路口行为数据提取.md](2025/A2_自然驾驶场景路口行为数据提取.md)
- **摘要：** 开发自然驾驶数据自动处理工具，包含一个定制 AI 模型从车内广角视频中检测驾驶员头部姿态，结合 YOLO 实现场景理解。路口标志检测率 100%，驾驶行为检测率 94%。
- **核心方法：** 广角头部姿态检测、YOLO 目标检测、规则推理

---

#### A3. 头部姿态 + 眼动追踪评估驾驶员接管准备度

- **标题：** Evaluating Driver Readiness in Conditionally Automated Vehicles from Eye-Tracking Data and Head Pose
- **作者：** Mostafa Kazemi, Mahdi Rezaei, Mohsen Azarmi
- **时间：** 2024-01
- **链接：** https://arxiv.org/abs/2401.11284
- **详细笔记：** [2025/A3_头部姿态眼动追踪评估驾驶员接管准备度.md](2025/A3_头部姿态眼动追踪评估驾驶员接管准备度.md)
- **摘要：** 融合头部姿态特征与眼动追踪数据，使用双向 LSTM 预测 SAE L3 自动驾驶接管准备度，在 DMD（Driver Monitoring Dataset）数据集上 MAE 0.363。
- **核心方法：** 双向 LSTM、头部姿态 + 眼动多模态融合、DMD 数据集

---

#### A4. IVGaze：车内视线估计（头部姿态为核心输入）

- **标题：** What Do You See in Vehicle? Comprehensive Vision Solution for In-Vehicle Gaze Estimation
- **作者：** Yihua Cheng, Yaning Zhu et al.
- **时间：** 2024-03
- **链接：** https://arxiv.org/abs/2403.15664
- **代码仓库：** https://github.com/yihuacheng/IVGaze
- **详细笔记：** [2025/A4_IVGaze车内视线估计.md](2025/A4_IVGaze车内视线估计.md)
- **摘要：** 发布 IVGaze 大规模车内视线数据集（125 名受试者，多头部和视线姿态），提出 Gaze Pyramid Transformer（GPT）及其双流变体 GazeDPTR，头部姿态是核心输入特征，最终进行视线区域分类。
- **核心方法：** ViT-based 视线金字塔、双流架构、透视变换、三平面视线区域分类

---

#### A5. EraW-Net：场景关联驾驶员注意力估计

- **标题：** EraW-Net: Enhance-Refine-Align W-Net for Scene-Associated Driver Attention Estimation
- **作者：** Jun Zhou, Chunsheng Liu et al.
- **时间：** 2024-08
- **链接：** https://arxiv.org/abs/2408.08570
- **详细笔记：** [2025/A5_EraW-Net场景关联驾驶员注意力估计.md](2025/A5_EraW-Net场景关联驾驶员注意力估计.md)
- **摘要：** 解决跨摄像头视角下驾驶员注意力与驾驶场景关联问题，W-Net 架构结合动态自适应滤波模块（DAF）提取运动模式和全局上下文共享模块（GCS），处理头部/眼部位置偏移问题。
- **核心方法：** W-Net、动态自适应滤波、全局上下文共享、频率-空间联合分析

---

### B. 通用头部姿态方法（可迁移至驾驶场景）

#### B1. 遮挡鲁棒头部姿态估计（遮挡聚类）

- **标题：** Latent Embedding Clustering for Occlusion Robust Head Pose Estimation
- **作者：** José Celestino, Manuel Marques, Jacinto C. Nascimento
- **时间：** 2024-03（IEEE FG 2024）
- **链接：** https://arxiv.org/abs/2403.20251
- **详细笔记：** [2025/B1_遮挡鲁棒头部姿态估计.md](2025/B1_遮挡鲁棒头部姿态估计.md)
- **摘要：** 无监督潜空间聚类方法，结合每个姿态角（偏航/俯仰/横滚）的回归和分类头，处理遮挡场景（墨镜、口罩等），在野外基准上竞争性准确率同时大幅减少数据需求。适用于驾驶员遮挡场景。
- **核心方法：** 无监督潜空间聚类、每角度回归 + 分类头

---

#### B2. TRGv2：双向 6DoF 头部姿态估计

- **标题：** Bidirectional Regression for Monocular 6DoF Head Pose Estimation and Reference System Alignment
- **作者：** Sungho Chun, Boeun Kim, Hyung Jin Chang, Ju Yong Chang
- **时间：** 2024-07（扩展版 2025-10）
- **链接：** https://arxiv.org/abs/2407.14136
- **详细笔记：** [2025/B2_TRGv2双向6DoF头部姿态估计.md](2025/B2_TRGv2双向6DoF头部姿态估计.md)
- **摘要：** 通过迭代精化建模面部几何与 6DoF 头部姿态的双向交互，提出跨数据集参考系对齐策略修正系统性偏差，在 ARKitFace、BIWI、DD-Pose 上评估（BIWI 大量用于车载研究）。
- **核心方法：** 迭代双向精化、关键点投影一致性、针孔相机深度估计、跨数据集参考系对齐

---

#### B3. OpenFace 3.0：多任务面部行为分析

- **标题：** OpenFace 3.0: A Lightweight Multitask System for Comprehensive Facial Behavior Analysis
- **作者：** Jiewen Hu, Leena Mathur, Paul Pu Liang, Louis-Philippe Morency
- **时间：** 2025-06
- **链接：** https://arxiv.org/abs/2506.02891
- **代码仓库：** https://github.com/CMU-MultiComp-Lab/OpenFace-3.0
- **详细笔记：** [2025/B3_OpenFace3.0多任务面部行为分析.md](2025/B3_OpenFace3.0多任务面部行为分析.md)
- **摘要：** 更新广泛使用的 OpenFace 工具包，统一多任务模型同时完成面部关键点检测、动作单元（AU）检测、眼动估计和面部情绪识别，支持多人群/多头部姿态/多光照训练，实时推理无需专用硬件。驾驶监控研究中常作为基线使用。
- **核心方法：** 参数共享多任务学习、多样化训练数据、实时推理

---

#### B4. NeckSense：生物阻抗可穿戴头部姿态追踪（新型模态）

- **标题：** From Neck to Head: Bio-Impedance Sensing for Head Pose Estimation
- **作者：** Mengxi Liu, Lala Shakti Swarup Ray et al.
- **时间：** 2025-07（修订 2026-01）
- **链接：** https://arxiv.org/abs/2507.12884
- **详细笔记：** [2025/B4_NeckSense生物阻抗可穿戴头部姿态追踪.md](2025/B4_NeckSense生物阻抗可穿戴头部姿态追踪.md)
- **摘要：** 提出 NeckSense 可穿戴项链，通过多通道生物阻抗传感器在颈部测量头部旋转时的组织阻抗变化，使用嵌入解剖约束先验的深度学习框架，平均顶点误差 25.9 mm，与视觉方法相当，且无需视线（隐私保护/遮挡场景可用）。
- **核心方法：** 多通道生物阻抗传感、解剖关节约束先验、深度学习

---

### C. 头部姿态用于行为预测与注意力分析

#### C1. 头部姿态预测人体动作（机器人 HRI 场景）

- **标题：** Anticipation through Head Pose Estimation: A Preliminary Study
- **作者：** Federico Figari Tomenotti, Nicoletta Noceti
- **时间：** 2024-08（RSS 2024 GROUND workshop）
- **链接：** https://arxiv.org/abs/2408.05516
- **详细笔记：** [2025/C1_头部姿态预测人体动作.md](2025/C1_头部姿态预测人体动作.md)
- **摘要：** 探索头部姿态作为预测性指标，用于人机交互中预测人类抓取和搬运动作。证明通过分析头部朝向、手部运动和物体位置之间的时空关系，短程动作预测可行。对驾驶员意图预测有参考价值。
- **核心方法：** 头部姿态 + 手部 + 物体时空推理、动作预期建模

---

#### C2. 隐私保护的上身姿态驱动视线检测

- **标题：** Upper-Body Pose-Based Gaze Estimation for Privacy-Preserving 3D Gaze Target Detection
- **作者：** Andrea Toaiari, Vittorio Murino et al.
- **时间：** 2024-09（ECCV 2024）
- **链接：** https://arxiv.org/abs/2409.17886
- **代码仓库：** https://github.com/intelligolabs/privacy-gtd-3D
- **详细笔记：** [2025/C2_隐私保护上身姿态驱动视线检测.md](2025/C2_隐私保护上身姿态驱动视线检测.md)
- **摘要：** 提出隐私保护方法，仅凭上身姿态（含头部朝向、手臂/手部位置）结合深度图推断 3D 视线方向和目标物体，无需面部图像，在 3D 视线目标检测基准上达到 SOTA，对车内隐私保护监控直接适用。
- **核心方法：** 上身姿态估计、深度图集成、无面部隐私保护流水线

---

### D. 头部追踪专题小结

| 分类 | 代表论文 | 主要用途 |
|---|---|---|
| 驾驶员接管准备度 | Driver-Net、Kazemi 2024 | 头部 + 眼动融合判断 L3 接管状态 |
| 自然驾驶行为分析 | Pundlik 2025 | 广角头部姿态 + 场景理解 |
| 视线 / 注意力区域 | IVGaze、EraW-Net | 头部姿态作为视线估计核心特征 |
| 遮挡鲁棒 HPE | Celestino 2024 | 墨镜/口罩遮挡场景下头部姿态稳定估计 |
| 精准 6DoF HPE | TRGv2 | 高精度头部 6 自由度姿态，BIWI 基准 |
| 多任务工具箱 | OpenFace 3.0 | 头部姿态 + AU + 视线 + 情绪一体化 |
| 新型传感模态 | NeckSense | 无摄像头生物阻抗头部追踪，隐私场景 |
| 行为预测 | Tomenotti 2024 | 头部姿态预测驾驶员/人类动作意图 |

**核心观察：**
1. 专用「驾驶员头部追踪」arXiv 论文稀少，主流以头部姿态作为 DMS 多模态特征之一
2. 头部姿态普遍与视线、眼动、疲劳联合建模，单独作为输出目标的研究多见于期刊（T-ITS、IEEE IV）
3. 遮挡鲁棒性和跨数据集域适应是当前头部姿态估计的核心挑战
4. NeckSense 等非视觉方案代表一个新兴方向，适用于摄像头被遮挡或隐私受限场景

---

## 五、延伸检索入口

- arXiv 驾驶员监控：https://arxiv.org/search/?searchtype=all&query=driver+monitoring+drowsiness&order=-announced_date_first
- Papers With Code 疲劳检测：https://paperswithcode.com/task/driver-drowsiness-detection
- Papers With Code 分心检测：https://paperswithcode.com/task/driver-distraction-detection
- GitHub topic - driver-monitoring-system：https://github.com/topics/driver-monitoring-system
- GitHub topic - drowsiness-detection：https://github.com/topics/drowsiness-detection
- GitHub topic - fatigue-detection：https://github.com/topics/fatigue-detection
