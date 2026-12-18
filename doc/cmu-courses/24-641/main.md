# 24-641 Application of AI and ML Methods for Modern Manufacturing

## Abstract

Manufacturing, the art of making things, is of increasing importance to economic stability and national security. While mechanical components have been manufactured by machines since the dawn of Industrial Revolution, recent developments in artificial intelligence (AI) and machine learning (ML) promise to change this area beyond imagination.

Through a series of projects, this course will introduce the AI and ML tools affecting the modern manufacturing techniques. The course will begin with a comprehensive review of the available manufacturing processes from nano to macro length scales. A high-level overview of the AI and ML methods will then be provided including computer vision techniques, LLMs, generative design etc. Using this knowledge, student groups will develop: (i) an automated defect detection system by training images of manufactured goods via an online CNN-based platform, (ii) a low-code agentic AI framework for controlling manufacturing processes, (iii) an AI-based workflow development and fabrication of part using 5-axis machining center; and (iv) virtual robot programming for typical industrial automation processes. Students will thus gain practical experience by using popular AI/ML frameworks to solve real-world manufacturing problems. This course is designed to equip students with the necessary skills to innovate and lead in the future of intelligent manufacturing. Students are expected to have an introductory background in AI / ML fundamentals (e.g., 24-787 or other equivalent course) and proficiency in basic Python programming.

## Learning Objectives:

- **Understand Manufacturing:** Categorize manufacturing techniques across various length scales, from nanotechnology to macro-scale industrial production. Evaluate specific manufacturing processes for different material/design requirements.
- **Apply AI & ML to Industrial Contexts:** Analyze how Large Language Models (LLMs), Generative Design, and Computer Vision specifically address bottlenecks in traditional manufacturing. Select appropriate AI/ML frameworks to optimize workflows, ranging from part design to quality control.
- **Develop Intelligent Inspection Systems:** Construct an automated defect detection system using CV techniques. Curate and preprocess image datasets of manufactured goods to train and validate vision-based inspection models.
- **Implement Agentic & Automated Control:** Design a low-code "agentic AI" framework capable of making autonomous decisions for controlling manufacturing hardware. Program virtual industrial robots to execute complex automation sequences, simulating real-world factory floor environments.
- **Execute Advanced Fabrication Workflows:** Integrate AI-based workflow developments with physical fabrication using a 5-axis machining center. Bridge the gap between digital design and physical output by managing the hand-off between AI optimization and machine tool execution.
- **Technical Leadership & Innovation:** Collaborate in multidisciplinary teams to solve open-ended industrial problems using Python-based AI tools. Critique the impact of intelligent manufacturing on economic stability, national security, and the future of the global workforce.

## 2026 Contents

### Lectures

#### Week 1

- {download}`Lecture 1 slides <2026/week-1/W1L1.pdf>`
- {download}`Lecture 2 slides <2026/week-1/W1L2.pdf>`

#### Week 2

- {download}`Lecture 2 slides <2026/week-2/W2L2.pdf>`
- {download}`Mathematics and mechanics of open-die forging <2026/week-2/Mathematics and mechanics behind open die forging.pdf>`
- {download}`Plasticity reading <2026/week-2/05.0_pp_17_29_Plasticity.pdf>`

#### Week 3

- {download}`Lecture 1 slides <2026/week-3/W3_L1.pdf>`
- {download}`Lecture 2 slides — AI and ML for manufacturing <2026/week-3/W3L2_AI and ML for manufacturing_rev3.pdf>`

#### Week 4

- {download}`Guest lecture on deep learning — Aswin Sankaranarayanan <2026/week-4/26_02_Aswin_ECE_DL.pdf>`
- {download}`Introduction to computer vision, part 1 <2026/week-4/W4L2_CV Introduction.pdf>`
- {download}`Introduction to computer vision, part 2 <2026/week-4/W4L2_CV Introduction2.pdf>`
- {download}`Multilayer perceptrons and backpropagation <2026/week-4/02c-MLP-backprop.pdf>`
- {download}`Backpropagation notes <2026/week-4/02d.Backpropagation.pdf>`
- {download}`Hinton neural networks paper <2026/week-4/Hinton NN Paper.pdf>`

#### Week 6

- {download}`Lecture 2 slides — large language models <2026/week-6/Panat_W6_L2_LLM_rev3.pdf>`
- {download}`Large language models for manufacturing paper <2026/week-6/LLMs for Manufacturing_Paper.pdf>`
- {download}`Remote control of a 3D printer <2026/week-6/Remote Control of 3D Printer.pdf>`

#### Week 10

- {download}`Digital twins for manufacturing — Gary Fedder, March 16 <2026/week-9/Fedder CMU 24-641 Guest Lecture - 16 March 2026.pdf>`

#### Week 11

- {download}`Lecture 1 slides <2026/week-11/W11_L1.pdf>`
- {download}`Lecture 1 slides (in-class version) <2026/week-11/W11_L1_class.pdf>`

#### Week 13

- {download}`Lecture 1 slides <2026/week-13/W13_L1.pdf>`
- {download}`Guest lecture on robotics for manufacturing — Lu Li <2026/week-13/CMU 24-641 S26 Guest Lec - Lu Li 20260405 S.pdf>`
- {download}`Robotics case studies — Lu Li <2026/week-13/CMU 24-641 S26 Guest Lec - Case Studies- Lu Li.pdf>`

#### Week 14

- {download}`AI and ML for advanced manufacturing — course summary <2026/week-14/W14L1_AIML for Adv Manufacturing Summary.pdf>`

### Projects

#### Project 1 — Real Time Defect Identification in 3D Printing

In this assignment, you will work in teams to detect and classify defects in the 3D printing process in real time using lightweight vision-based machine learning models optimized for limited memory usage. The objective is to apply modern AI technologies to identify and correct manufacturing defects in real time, thereby improving process efficiency and product quality.

- {download}`Manufacturing defect identification assignment <2026/project-1/Manufacturing Defect Identification_rev7.pdf>`

#### Project 2 — LLM 3D printing control

In this assignment, you will work in teams to integrate agentic LLMs as autonomous controllers within 3D manufacturing workflows. The goal is to design, simulate, and propose a system in which the LLM functions not merely as a passive assistant but as an active agent capable of monitoring, making decisions, and dynamically controlling various stages of the additive manufacturing process.

- {download}`Agentic LLM manufacturing control assignment <2026/project-2/Agentic LLM Manufacturing Control_rev5.pdf>`
- {download}`LLM assignment instructions <2026/project-2/LLM Assignment Instructions.pdf>`
- {download}`Klipper API reference <2026/project-2/Klipper API_rev5.pdf>`
- <a href="https://youtu.be/WWvr9iMRhoE" target="_blank" rel="noopener">LLM demo instructions (video)</a>

#### Project 3 — AI for computer-aided manufacturing

In this assignment, you will work in teams to manufacture a selected part by generating its CAD model using a LLM and following a complete CAD/CAM workflow on a Haas 5-axis machine. You will explore the capabilities and limitations of LLMs in creating CAD models through text-based prompts and iteratively refine the design to meet the exact specifications of your chosen part.

- {download}`Text-to-CAD and machining assignment <2026/project-3/24641_Project-3_Text to CAD and Machining-3_11_26.pdf>`
- {download}`Bracket drawing <2026/project-3/Bracket_v4_revB.pdf>`
- {download}`Debossed CMU part drawing <2026/project-3/Debosseed_CMU_v2_revB.pdf>`
- {download}`Pyramid drawing <2026/project-3/Pyramid_v3_revB.pdf>`
- <a href="https://youtu.be/o_2sekRrfPk" target="_blank" rel="noopener">Text to CAD (video)</a>
- <a href="https://youtu.be/vN3KsvM68sw" target="_blank" rel="noopener">CAM software setup (video)</a>
- <a href="https://youtu.be/ZFDVRC3mefI" target="_blank" rel="noopener">Toolpaths and machining strategy (video)</a>
- <a href="https://youtu.be/wBx8WqkoHxo" target="_blank" rel="noopener">G-code generation (video)</a>

#### Project 4 — Robotics automation in Manufacturing

The objective of this assignment is to familiarize students with CoppeliaSim and demonstrate how robotics can be applied to common manufacturing processes. Through simulation, students will learn to program and execute robotic tasks such as movement coordination and workflow optimization within a manufacturing cell.

- {download}`Robotics in manufacturing assignment <2026/project-4/Robotics in Manufacturing_rev9.pdf>`
- {download}`CoppeliaSim guide <2026/project-4/Coppelia_Guide.pdf>`
- {download}`Kinova safety specifications <2026/project-4/Kinova Safety Specs.pdf>`
- {download}`Kinova Gen3 Lite safety instructions <2026/project-4/KINOVA_Gen3_Lite_Safety_Instructions.pdf>`
