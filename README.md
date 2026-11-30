<div align="center">

# Awesome Craft HomeRobot [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of open-source home robots, centred on robot vacuums, including open vacuum builds, cloud-free firmware and local control for vacuums you own, Home Assistant integrations and map cards, ROS 2 home navigation, mobile manipulators and lawn-mower robots.

<img src="assets/craft-homerobot.svg" alt="Pixel-art evening workshop with a small house model, a round robot vacuum on a wooden floor, a workbench with a simple printer frame and a tiny arm, labelled CRAFT HOME" width="100%">

![Tools](https://img.shields.io/badge/tools-38-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-8-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-105.1k-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/Awesome-Craft-HomeRobot?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/Awesome-Craft-HomeRobot/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/Awesome-Craft-HomeRobot?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/Awesome-Craft-HomeRobot/commits/main)

</div>

This list covers open-source home robots, with robot vacuums at the centre: open vacuum hardware and firmware, cloud-free local control for a commercial vacuum you already own, Home Assistant integrations and map cards, ROS 2 home navigation and SLAM, open mobile manipulators, educational indoor bases and lawn-mower robots. It is narrower than Awesome Craft Robotics, which remains the list for general robotics middleware, arms, humanoids and simulation. Nav2, LeRobot and SO-ARM100 appear here only as short pointers to that list. Descriptions come from each project's own README. Cloud-free firmware and local-control tools are listed only where they can be run on hardware you own; installing them may void a manufacturer's warranty, and this list does not document installation, flashing or rooting procedures. Every GitHub entry below was checked on 2026-11-21.

## Contents

- [Dashboard](#dashboard)
- [Open robot-vacuum hardware](#open-robot-vacuum-hardware)
- [Cloud-free firmware and local control](#cloud-free-firmware-and-local-control)
- [Home Assistant integrations and map cards](#home-assistant-integrations-and-map-cards)
- [ROS 2 home navigation and SLAM](#ros-2-home-navigation-and-slam)
- [Mobile manipulators and home-assistant robots](#mobile-manipulators-and-home-assistant-robots)
- [Educational indoor robots](#educational-indoor-robots)
- [Lawn-mower robots](#lawn-mower-robots)
- [Learning and documentation](#learning-and-documentation)
- [Related lists](#related-lists)
- [Star history](#star-history)

## Dashboard

<style>
.ev-fact{border-bottom:3px solid #0f172a;padding-bottom:1px}
.ev-goal{border-bottom:3px dashed #0f172a;padding-bottom:1px}
.ev-est{border-bottom:3px dotted #0f172a;padding-bottom:1px}
</style>

<table>
<tr>
<td align="center"><h2><span class="ev-fact">38</span></h2>listed projects</td>
<td align="center"><h2><span class="ev-fact">8</span></h2>categories</td>
<td align="center"><h2><span class="ev-est">105.1k</span></h2>combined GitHub stars</td>
<td align="center"><h2><span class="ev-est">16.3k</span></h2>combined forks</td>
<td align="center"><h2><span class="ev-est">15/38</span></h2>pushed in the last 30 days</td>
<td align="center"><h2><span class="ev-fact">9</span></h2>languages</td>
</tr>
</table>

**Evidence tags**

<table>
<tr><th>Tag</th><th>Style</th><th>Meaning</th></tr>
<tr><td><span class="ev-fact">FACT</span></td><td>solid underline</td><td>A measured figure, with the source named.</td></tr>
<tr><td><span class="ev-goal">GOAL</span></td><td>dashed underline</td><td>A stated roadmap, price, ship date or plan, not a result.</td></tr>
<tr><td><span class="ev-est">ESTIMATE</span></td><td>dotted underline</td><td>A sum or count we computed from the facts.</td></tr>
</table>

This snapshot's dashboard has no GOAL figures. None of the dashboard numbers come from project roadmaps.

**Sources and method**

- Star counts, fork counts, licences and archived flags are <span class="ev-fact">FACT</span> values from each project's public GitHub repository page on 2026-11-21. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates are <span class="ev-fact">FACT</span> values from each repository's commits Atom feed on 2026-11-21. Existence of every GitHub URL was checked with `git ls-remote`.
- Primary languages are <span class="ev-fact">FACT</span> values from the shields.io GitHub linguist language badge on 2026-11-21. Repositories with no detectable language are omitted from the language count.
- Combined stars (<span class="ev-est">105.1k</span>) and combined forks (<span class="ev-est">16.3k</span>) are <span class="ev-est">ESTIMATE</span>s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted (38 of 38 entries for stars, 38 of 38 for forks).
- Pushed in the last 30 days (<span class="ev-est">15/38</span>) is an <span class="ev-est">ESTIMATE</span>: the number of listed entries whose FACT last-push date is on or after 2026-10-22. The denominator is the number of entries for which a date was counted.
- Language and category counts, and the licence badges, are <span class="ev-est">ESTIMATE</span>s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.

### 🏆 Leaderboard

Star counts in this table are FACT values from the snapshot. The bars are only a visual scale.

<table>
<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>
<tr><td align="center">🥇</td><td><b>LeRobot</b></td><td>Mobile manipulators and home-assistant robots</td><td align="right"><span class="ev-fact">29.0k</span></td><td><code>████████████████████</code></td></tr>
<tr><td align="center">🥈</td><td><b>OOMWOO</b></td><td>Open robot-vacuum hardware</td><td align="right"><span class="ev-fact">13.2k</span></td><td><code>█████████</code></td></tr>
<tr><td align="center">🥉</td><td><b>Valetudo</b></td><td>Cloud-free firmware and local control</td><td align="right"><span class="ev-fact">10.0k</span></td><td><code>███████</code></td></tr>
<tr><td align="center">4</td><td><b>SO-ARM100</b></td><td>Mobile manipulators and home-assistant robots</td><td align="right"><span class="ev-fact">8.2k</span></td><td><code>██████</code></td></tr>
<tr><td align="center">5</td><td><b>OpenMower</b></td><td>Lawn-mower robots</td><td align="right"><span class="ev-fact">6.8k</span></td><td><code>█████</code></td></tr>
<tr><td align="center">6</td><td><b>XLeRobot</b></td><td>Mobile manipulators and home-assistant robots</td><td align="right"><span class="ev-fact">5.8k</span></td><td><code>████</code></td></tr>
<tr><td align="center">7</td><td><b>Nav2</b></td><td>ROS 2 home navigation and SLAM</td><td align="right"><span class="ev-fact">5.1k</span></td><td><code>████</code></td></tr>
<tr><td align="center">8</td><td><b>python-miio</b></td><td>Cloud-free firmware and local control</td><td align="right"><span class="ev-fact">4.3k</span></td><td><code>███</code></td></tr>
<tr><td align="center">9</td><td><b>OpenBot</b></td><td>Educational indoor robots</td><td align="right"><span class="ev-fact">3.7k</span></td><td><code>███</code></td></tr>
<tr><td align="center">10</td><td><b>SLAM Toolbox</b></td><td>ROS 2 home navigation and SLAM</td><td align="right"><span class="ev-fact">2.7k</span></td><td><code>██</code></td></tr>
</table>


### Stars by category

These category totals are ESTIMATE sums of the per-repository FACT star counts.

```mermaid
pie showData
    title Combined GitHub stars by category
    "Open robot-vacuum hardware" : 13949
    "Cloud-free firmware and local control" : 17063
    "Home Assistant integrations and map cards" : 7944
    "ROS 2 home navigation and SLAM" : 7813
    "Mobile manipulators and home-assistant robots" : 47195
    "Educational indoor robots" : 4028
    "Lawn-mower robots" : 7137
    "Learning and documentation" : 17
```

### Licences

![Apache-2.0](https://img.shields.io/badge/Apache--2.0-16-64748b?style=flat-square) ![MIT](https://img.shields.io/badge/MIT-10-64748b?style=flat-square) ![Custom](https://img.shields.io/badge/Custom-4-64748b?style=flat-square) ![GPL-3.0](https://img.shields.io/badge/GPL--3.0-3-64748b?style=flat-square) ![None](https://img.shields.io/badge/None-2-64748b?style=flat-square) ![BSD-3-Clause](https://img.shields.io/badge/BSD--3--Clause-2-64748b?style=flat-square) ![LGPL-2.1](https://img.shields.io/badge/LGPL--2.1-1-64748b?style=flat-square)

These badge counts are ESTIMATE tallies of the SPDX identifier recorded for each repository. "Custom" or "None" means GitHub could not match a standard SPDX licence. Where a licence file in the tree could be read, the entry text names it. Read each project licence before you use it. Mixed-licence repositories, non-OSI licences, source-available or open-core projects, official mirrors, archived trees and tools that may void a manufacturer's warranty are flagged in the entry text.

## Open robot-vacuum hardware

Open designs and firmware for a vacuum you can build yourself, plus libraries for salvaged vacuum LiDARs. OOMWOO is listed with the caveats from its own README: early development, simulation-only for a physical build today, and a hardware-file licence still to be decided.

- [CleanIt](https://github.com/Sollimann/CleanIt) - Open-source autonomy software in Rust, with gRPC, for Roomba-series robot vacuum cleaners, covering motion planning, guidance and control, mission control and visualisation. The README describes the project as under development, and the last push in this snapshot was 2025-11-19. Stale: last push 2025-11-19, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/Sollimann/CleanIt?style=flat-square&label=%E2%AD%90)
- [LDS](https://github.com/kaiaai/LDS) - An Arduino library for laser distance-scan sensors used with the kaia.ai home-robot platform, with support for many 2D LiDAR models including units found in Xiaomi and Roborock vacuums. ![Stars](https://img.shields.io/github/stars/kaiaai/LDS?style=flat-square&label=%E2%AD%90)
- [OOMWOO](https://github.com/makerspet/oomwoo) - An open-source home robot vacuum you can build yourself, using Raspberry Pi, 3D printing, Home Assistant, Arduino and ROS 2, with an affordable 2D LiDAR for mapping and autonomous navigation and with local operation and no cloud required for regular functionality. The project's README says this is early development: it is not physically buildable yet, you can run it in simulation today, and hardware design files, once added, are to be released under an open hardware licence that is still to be decided. Code is Apache-2.0. ![Stars](https://img.shields.io/github/stars/makerspet/oomwoo?style=flat-square&label=%E2%AD%90)
- [OOMWOO I/O Board](https://github.com/makerspet/oomwoo-pcb) - KiCad designs for the OOMWOO I/O board, including a v1 STM32 board that uses a smartphone for compute and a planned Raspberry Pi CM4/CM5 carrier, plus a charging-only dock. This is part of the OOMWOO project, whose README says hardware-file licences are still to be decided. ![Stars](https://img.shields.io/github/stars/makerspet/oomwoo-pcb?style=flat-square&label=%E2%AD%90)
- [OOMWOO Install](https://github.com/makerspet/oomwoo-install) - Raspberry Pi software and development-environment scripts for the OOMWOO open-source robot vacuum, covering ROS 2, Docker and Ubuntu. GitHub marks this repository as a fork. ![Stars](https://img.shields.io/github/stars/makerspet/oomwoo-install?style=flat-square&label=%E2%AD%90)
- [VacuumTiger](https://github.com/codetiger/VacuumTiger) - A modular, configuration-driven open-source firmware stack for building autonomous vacuum robots, with sensors and actuators defined in TOML and a TCP stream intended for use with a SLAM application. ![Stars](https://img.shields.io/github/stars/codetiger/VacuumTiger?style=flat-square&label=%E2%AD%90)

## Cloud-free firmware and local control

Tools that let you run a commercial vacuum you already own without the vendor cloud. Entries are limited to software that is legal to run on hardware you own. Installing a cloud replacement or a local server may void the manufacturer's warranty. This list does not document installation, flashing or rooting procedures.

- [Bumper](https://github.com/bmartin5692/bumper) - A standalone, self-hosted implementation of the central server used by Ecovacs vacuum robots, so the robots and app can be kept off the vendor servers. The README calls the software experimental and says the master branch is unstable. This repository looks unmaintained, with the last push on 2021-06-05. Run it only on a vacuum you own; doing so may void the manufacturer's warranty. This list does not document installation steps. Stale: last push 2024-08-05, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/bmartin5692/bumper?style=flat-square&label=%E2%AD%90)
- [Congatudo](https://github.com/congatudo/Congatudo) - A cloud replacement for vacuum robots that enables local-only operation, with a responsive web interface. It is not a custom firmware, and it is based on Valetudo. Run it only on a vacuum you own; doing so may void the manufacturer's warranty. This list does not document installation steps. ![Stars](https://img.shields.io/github/stars/congatudo/Congatudo?style=flat-square&label=%E2%AD%90)
- [dorita980](https://github.com/koalazak/dorita980) - An unofficial Node.js library for wifi-enabled iRobot Roomba robots, able to send commands through the iRobot cloud API or directly on the local network for home-automation projects. Local use may void a manufacturer's warranty. This list does not document installation steps. ![Stars](https://img.shields.io/github/stars/koalazak/dorita980?style=flat-square&label=%E2%AD%90)
- [python-miio](https://github.com/rytilahti/python-miio) - A Python library and command-line tool for controlling devices that use Xiaomi's miIO and MIoT protocols. It is a community project and is not affiliated with the device vendors. Use it only with hardware you own; some setups may void a manufacturer's warranty. ![Stars](https://img.shields.io/github/stars/rytilahti/python-miio?style=flat-square&label=%E2%AD%90)
- [python-roborock](https://github.com/Python-roborock/python-roborock) - A Python library and command-line tool for online and offline control of Roborock vacuums. Use it only with a vacuum you own; some setups may void a manufacturer's warranty. ![Stars](https://img.shields.io/github/stars/Python-roborock/python-roborock?style=flat-square&label=%E2%AD%90)
- [Valetudo](https://github.com/Hypfer/Valetudo) - A cloud replacement for vacuum robots enabling local-only operation. It is not a custom firmware. It provides a responsive web interface, a REST API and MQTT integration with Home Assistant and other smart-home systems. Run it only on a vacuum you own; doing so may void the manufacturer's warranty. This list does not document installation steps. ![Stars](https://img.shields.io/github/stars/Hypfer/Valetudo?style=flat-square&label=%E2%AD%90)
- [Valetudo RE](https://github.com/rand256/valetudo) - A fork of Valetudo that adds features such as multi-zone selection, configurable virtual walls and forbidden zones, and extra MQTT options, with documented support centred on Roborock S5 and the first-generation Xiaomi Mi Robot Vacuum. The last push in this snapshot was 2025-08-19. Run it only on a vacuum you own; doing so may void the manufacturer's warranty. This list does not document installation steps. Stale: last push 2025-08-19, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/rand256/valetudo?style=flat-square&label=%E2%AD%90)

## Home Assistant integrations and map cards

Custom integrations and Lovelace cards for robot vacuums, including live map views. Official Home Assistant core integrations are not given a second repository entry here. The archived Roborock custom component is listed only as a pointer to the official core integration.

- [Congatudo add-on](https://github.com/congatudo/congatudo-add-on) - A Home Assistant add-on for Congatudo, aimed at a vendor-agnostic cloud replacement for Cecotec Conga vacuum robots. The last push in this snapshot was 2025-07-16. Run it only on a vacuum you own; doing so may void the manufacturer's warranty. Stale: last push 2025-07-16, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/congatudo/congatudo-add-on?style=flat-square&label=%E2%AD%90)
- [Dreame Vacuum](https://github.com/Tasshack/dreame-vacuum) - A Home Assistant integration that aims to be a complete app replacement for Dreame robot vacuums, with live and multi-floor map support, room settings and an interactive map editor, configurable with a vendor account or fully locally without the cloud. ![Stars](https://img.shields.io/github/stars/Tasshack/dreame-vacuum?style=flat-square&label=%E2%AD%90)
- [MQTT Vacuum Camera](https://github.com/sca075/mqtt_vacuum_camera) - A Home Assistant camera integration that decodes and renders real-time vacuum maps over MQTT for vacuums running Valetudo, Valetudo RE or Congatudo, with a HACS install path. The README states that it is an unofficial project and is not affiliated with valetudo.cloud. ![Stars](https://img.shields.io/github/stars/sca075/mqtt_vacuum_camera?style=flat-square&label=%E2%AD%90)
- [Roborock custom integration](https://github.com/humbertogontijo/homeassistant-roborock) - A Home Assistant custom integration that uses devices from the Roborock app. This repository is archived. The README recommends switching to the official core Home Assistant Roborock integration, and says most maintainer time now goes there. ![Stars](https://img.shields.io/github/stars/humbertogontijo/homeassistant-roborock?style=flat-square&label=%E2%AD%90)
- [Vacuum Card](https://github.com/denysdovhan/vacuum-card) - A Lovelace card for Home Assistant that displays a vacuum cleaner's state and lets you control the robot, written because Home Assistant has no built-in vacuum card by default. ![Stars](https://img.shields.io/github/stars/denysdovhan/vacuum-card?style=flat-square&label=%E2%AD%90)
- [Xiaomi Cloud Map Extractor](https://github.com/PiotrMachowski/Home-Assistant-custom-components-Xiaomi-Cloud-Map-Extractor) - A Home Assistant custom integration that presents a live map view for Xiaomi, Roborock, Viomi, Roidmi and Dreame vacuums without a need for rooting. The last push in this snapshot was 2025-07-04. ![Stars](https://img.shields.io/github/stars/PiotrMachowski/Home-Assistant-custom-components-Xiaomi-Cloud-Map-Extractor?style=flat-square&label=%E2%AD%90)
- [Xiaomi Vacuum Map Card](https://github.com/PiotrMachowski/lovelace-xiaomi-vacuum-map-card) - A Lovelace card that provides a user-friendly way to fully control map-based vacuums in Home Assistant, with support that includes Xiaomi, Roborock, Viomi, Dreame, Roidmi, Valetudo, Valetudo RE, Neato, Wyze, Roomba and Ecovacs. ![Stars](https://img.shields.io/github/stars/PiotrMachowski/lovelace-xiaomi-vacuum-map-card?style=flat-square&label=%E2%AD%90)

## ROS 2 home navigation and SLAM

Navigation and mapping stacks used by indoor home robots. Nav2 is listed in full in Awesome Craft Robotics, so the entry here is a short pointer. slam_toolbox is not in that list and has a full entry.

- [Nav2](https://github.com/ros-navigation/navigation2) - ROS 2 navigation framework and system. Also listed in Awesome Craft Robotics. GitHub reports no SPDX identifier at the repository root; the licence file says unmarked files are Apache-2.0, with some packages under LGPL-2.1-or-later or BSD-3-Clause. ![Stars](https://img.shields.io/github/stars/ros-navigation/navigation2?style=flat-square&label=%E2%AD%90)
- [SLAM Toolbox](https://github.com/SteveMacenski/slam_toolbox) - A ROS library for lifelong mapping and localization in potentially massive maps, and the currently supported ROS 2 SLAM library used with Nav2. ![Stars](https://img.shields.io/github/stars/SteveMacenski/slam_toolbox?style=flat-square&label=%E2%AD%90)

## Mobile manipulators and home-assistant robots

Open mobile-manipulator and home-assistant robot projects, including LeRobot-based home platforms such as XLeRobot and LeKiwi, and the open software for Hello Robot Stretch. LeRobot and SO-ARM100 are listed in Awesome Craft Robotics, so those entries are short pointers.

- [Bambot](https://github.com/timqian/bambot) - A project for playing with open-source, low-cost AI robots, also used as a base by XLeRobot. The last push in this snapshot was 2025-07-14. Stale: last push 2025-07-14, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/timqian/bambot?style=flat-square&label=%E2%AD%90)
- [Home-Robot](https://github.com/facebookresearch/home-robot) - An open-source robotic mobile-manipulation stack for getting started with tasks such as Open Vocabulary Mobile Manipulation on a low-cost mobile manipulator. This repository looks unmaintained, with the last push on 2024-05-24. Stale: last push 2024-06-08, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/facebookresearch/home-robot?style=flat-square&label=%E2%AD%90)
- [LeKiwi](https://github.com/SIGRobotics-UIUC/LeKiwi) - A low-cost mobile manipulator with a holonomic three-wheel kiwi drive, designed to be built and used with LeRobot. ![Stars](https://img.shields.io/github/stars/SIGRobotics-UIUC/LeKiwi?style=flat-square&label=%E2%AD%90)
- [LeRobot](https://github.com/huggingface/lerobot) - A Hugging Face library of models, datasets and tools for real-world robotics in PyTorch, including a hardware-agnostic Python interface and policies for training and deployment. Also listed in Awesome Craft Robotics. Deploying a policy on a physical robot can injure people and damage hardware. ![Stars](https://img.shields.io/github/stars/huggingface/lerobot?style=flat-square&label=%E2%AD%90)
- [SO-ARM100](https://github.com/TheRobotStudio/SO-ARM100) - Standard Open Arm 100 hardware project, covering the SO-100 and later SO-101 low-cost arms used with LeRobot. Also listed in Awesome Craft Robotics. ![Stars](https://img.shields.io/github/stars/TheRobotStudio/SO-ARM100?style=flat-square&label=%E2%AD%90)
- [Stretch AI](https://github.com/hello-robot/stretch_ai) - Code for building intelligent behaviours on Hello Robot Stretch mobile manipulators, including grasping, manipulation, mapping, navigation and language-driven agents. This repository is archived. The README says the demo is for Stretch RE1, RE2 and SE3, with Stretch 4 work in a separate repository, and reports a known remote-execution issue in how the demo deserializes messages. ![Stars](https://img.shields.io/github/stars/hello-robot/stretch_ai?style=flat-square&label=%E2%AD%90)
- [Stretch Body](https://github.com/hello-robot/stretch_body) - Python packages for interacting with the hardware of Hello Robot Stretch 1–3 mobile manipulators, including a library and command-line tools. GitHub reports no SPDX identifier at the repository root; subdirectory licence files include GNU LGPLv3 for the body package. The README points Stretch 4 users to a separate repository. ![Stars](https://img.shields.io/github/stars/hello-robot/stretch_body?style=flat-square&label=%E2%AD%90)
- [Stretch ROS 2](https://github.com/hello-robot/stretch_ros2) - ROS 2 Humble packages for Hello Robot Stretch mobile manipulators, including drivers, Nav2 and slam_toolbox integration, calibration, simulation and manipulation demos. Licences are mixed across packages, including Apache-2.0, GPLv3, LGPLv3 and the BSD 3-Clause Clear Licence. ![Stars](https://img.shields.io/github/stars/hello-robot/stretch_ros2?style=flat-square&label=%E2%AD%90)
- [XLeRobot](https://github.com/Vector-Wangel/XLeRobot) - A low-cost embodied-AI home robot project built on LeRobot, SO-100/SO-101, LeKiwi and Bambot, aimed at bringing a dual-arm mobile manipulator to developers. ![Stars](https://img.shields.io/github/stars/Vector-Wangel/XLeRobot?style=flat-square&label=%E2%AD%90)

## Educational indoor robots

Indoor educational mobile bases often used at home or in classrooms, including OpenBot, TurtleBot 4 and the iRobot Create 3 documentation and simulator.

- [Create 3 documentation](https://github.com/iRobotEducation/create3_docs) - Source for the iRobot Create 3 educational robot documentation, published at the project's documentation site. ![Stars](https://img.shields.io/github/stars/iRobotEducation/create3_docs?style=flat-square&label=%E2%AD%90)
- [Create 3 Simulator](https://github.com/iRobotEducation/create3_sim) - A ROS 2 simulation stack for the iRobot Create 3 educational robot, with support for Gazebo Harmonic. ![Stars](https://img.shields.io/github/stars/iRobotEducation/create3_sim?style=flat-square&label=%E2%AD%90)
- [OpenBot](https://github.com/ob-f/OpenBot) - A project that uses a smartphone as the brain of a low-cost robot, with a small electric-vehicle body and an Android software stack for workloads such as person following and real-time autonomous navigation. ![Stars](https://img.shields.io/github/stars/ob-f/OpenBot?style=flat-square&label=%E2%AD%90)
- [TurtleBot 4](https://github.com/turtlebot/turtlebot4) - Common ROS packages for TurtleBot 4, an open educational indoor robot platform. The last push in this snapshot was 2025-09-09. See the TurtleBot 4 user manual for details. Stale: last push 2025-09-09, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/turtlebot/turtlebot4?style=flat-square&label=%E2%AD%90)

## Lawn-mower robots

Open conversions of consumer robotic lawn mowers and a related motor controller. Creative Commons non-commercial licences are not OSI-approved and are flagged.

- [OpenMower](https://github.com/ClemensElflein/OpenMower) - A DIY project for upgrading cheap off-the-shelf robotic mowers into smart, RTK GPS-based lawn-mowing robots. This repository is the central entry point for the OpenMower project. The licence is Creative Commons Attribution-NonCommercial-ShareAlike 4.0, which is not an OSI licence and bars commercial use. ![Stars](https://img.shields.io/github/stars/ClemensElflein/OpenMower?style=flat-square&label=%E2%AD%90)
- [xESC](https://github.com/ClemensElflein/xESC) - A low-cost electronic speed-controller design for brushless DC motors, in sensored and sensorless modes, made for robotics use and used with OpenMower. The licence is Creative Commons Attribution-NonCommercial-ShareAlike 4.0, which is not an OSI licence and bars commercial use. ![Stars](https://img.shields.io/github/stars/ClemensElflein/xESC?style=flat-square&label=%E2%AD%90)

## Learning and documentation

Official tutorials and documentation for the platforms above. OOMWOO, Valetudo, Nav2 and Create 3 also keep docs in their main project repositories.

- [Stretch Tutorials](https://github.com/hello-robot/stretch_tutorials) - Tutorials for programming Hello Robot Stretch mobile manipulators, organised into tracks for development concepts, the Python SDK and the ROS 2 SDK. GitHub reports no SPDX identifier at the repository root; the licence file is Apache-2.0. ![Stars](https://img.shields.io/github/stars/hello-robot/stretch_tutorials?style=flat-square&label=%E2%AD%90)

## Related lists

Other lists in the Awesome Craft series:

- [Awesome Craft](https://github.com/EdisonTKPcom/Awesome-Craft) - A curated list of open-source, self-hostable alternatives to popular SaaS tools.
- [Awesome Craft 3DPrinting](https://github.com/EdisonTKPcom/Awesome-Craft-3DPrinting) - A curated list of open-source 3D printing tools, including slicers, firmware, printer hosts, CAD and model tools, mesh repair, printer designs, resin tools and AI print-failure detection.
- [Awesome Craft Agents](https://github.com/EdisonTKPcom/Awesome-Craft-Agents) - A curated list of open-source chat apps, coding agents, code editors, self-hosted agent bots, multi-agent orchestration, agent tools for computer use and scraping, security agents, workflow automation and image-generation UIs.
- [Awesome Craft AI](https://github.com/EdisonTKPcom/Awesome-Craft-AI) - A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure.
- [Awesome Craft AWS](https://github.com/EdisonTKPcom/Awesome-Craft-AWS) - A curated list of open-source tools for Amazon Web Services, including official SDKs and CLIs, infrastructure as code, local emulators, EKS and container tools, serverless frameworks, AI tooling, cost and FinOps utilities, security posture tools and learning material.
- [Awesome Craft Azure](https://github.com/EdisonTKPcom/Awesome-Craft-Azure) - A curated list of open-source tools for Microsoft Azure, including official SDKs and CLIs, Bicep and ARM tooling, Terraform and Pulumi providers, AKS and container tools, Functions and local emulators, cost and security tooling and learning material.
- [Awesome Craft Bitcoin](https://github.com/EdisonTKPcom/Awesome-Craft-Bitcoin) - A curated list of open-source Bitcoin full nodes, Lightning implementations, wallets, libraries, explorers, hardware-wallet firmware and self-hosted node operating systems.
- [Awesome Craft BSC](https://github.com/EdisonTKPcom/Awesome-Craft-BSC) - A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB.
- [Awesome Craft Canva](https://github.com/EdisonTKPcom/Awesome-Craft-Canva) - A curated list of open-source tools in the Canva ecosystem, including official Apps SDK and Connect API starter kits, Canva CLI and n8n tooling, agent skills and MCP clients, community Connect API integrations, and open-source design editors, canvas libraries and programmatic graphics tools.
- [Awesome Craft ClickUp](https://github.com/EdisonTKPcom/Awesome-Craft-ClickUp) - A curated list of open-source ClickUp tools, including API clients, CLIs, MCP servers and self-hosted project-management alternatives.
- [Awesome Craft CodeGen](https://github.com/EdisonTKPcom/Awesome-Craft-CodeGen) - A curated list of open-source code-generation tools, including open code models, DeepSeek models and tooling, coding harnesses, app and UI generators, IDE assistants, review and test generators, local serving, benchmarks and prompt collections.
- [Awesome Craft Copilot](https://github.com/EdisonTKPcom/Awesome-Craft-Copilot) - A curated list of open-source tools for Microsoft 365 Copilot, including the Agents Toolkit, declarative agents, Copilot Studio, Graph connectors, the Agents SDK, samples and prompt libraries.
- [Awesome Craft Creative](https://github.com/EdisonTKPcom/Awesome-Craft-Creative) - A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design.
- [Awesome Craft CUDA](https://github.com/EdisonTKPcom/Awesome-Craft-CUDA) - A curated list of open-source CUDA and GPU-programming tools, including NVIDIA open libraries and samples, kernel DSLs and compilers, attention and LLM kernels, Python GPU computing, profiling and debugging, portability projects, containers and cluster tools, and learning material.
- [Awesome Craft Cybersecurity](https://github.com/EdisonTKPcom/Awesome-Craft-Cybersecurity) - A curated list of open-source cybersecurity tools, including recon and scanning, web app testing, vulnerability and secrets scanning, SIEM and detection, network monitoring and IDS, cloud and container security, forensics, threat intelligence and AI security.
- [Awesome Craft Databricks](https://github.com/EdisonTKPcom/Awesome-Craft-Databricks) - A curated list of open-source tools in the Databricks ecosystem, including Apache Spark and Delta Lake, Unity Catalog, MLflow, Mosaic training libraries, official SDKs and CLIs, SQL connectors, Terraform and dbt tooling, Databricks Labs utilities, and lakehouse interop projects.
- [Awesome Craft DeepSeek](https://github.com/EdisonTKPcom/Awesome-Craft-DeepSeek) - A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models.
- [Awesome Craft DesignSystem](https://github.com/EdisonTKPcom/Awesome-Craft-DesignSystem) - A curated list of open-source design-system tools, including design editors and Figma alternatives, component libraries, company design systems, design tokens, documentation workshops, Figma API and MCP tools, AI design-to-code agents and accessibility linters.
- [Awesome Craft DevOps](https://github.com/EdisonTKPcom/Awesome-Craft-DevOps) - A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools.
- [Awesome Craft DNA](https://github.com/EdisonTKPcom/Awesome-Craft-DNA) - A curated list of open-source tools for DNA, genomics and synthetic biology.
- [Awesome Craft Dynamics365](https://github.com/EdisonTKPcom/Awesome-Craft-Dynamics365) - A curated list of open-source tools for Microsoft Dynamics 365, Dataverse and Power Platform, including admin toolboxes, PCF controls, CLI and ALM, SDKs, testing, starter kits and data migration.
- [Awesome Craft Ethereum](https://github.com/EdisonTKPcom/Awesome-Craft-Ethereum) - A curated list of verified open-source Ethereum clients, SDKs, dev frameworks, wallets and security tools.
- [Awesome Craft EV](https://github.com/EdisonTKPcom/Awesome-Craft-EV) - A curated list of open-source software and hardware for electric vehicles and charging.
- [Awesome Craft GCP](https://github.com/EdisonTKPcom/Awesome-Craft-GCP) - A curated list of open-source tools for Google Cloud, including official client libraries, Terraform and Pulumi providers, the Cloud Foundation Toolkit, GKE and container tools, local emulators, Functions Framework and Cloud Run samples, data and BigQuery tools, Vertex AI and MCP tooling, security and FinOps utilities and learning material.
- [Awesome Craft Gemini](https://github.com/EdisonTKPcom/Awesome-Craft-Gemini) - A curated list of open-source tools around Google Gemini and NotebookLM, including official CLIs and SDKs, cookbooks, the Agent Development Kit, NotebookLM alternatives, podcast generators and unofficial NotebookLM tooling.
- [Awesome Craft GitHub](https://github.com/EdisonTKPcom/Awesome-Craft-GitHub) - A curated list of open-source tools for GitHub and GitHub Copilot, including the gh CLI and extensions, GitHub Actions, Octokit SDKs, the GitHub MCP server, Copilot SDK and CLI, prompt collections, Copilot alternatives, Probot apps, self-hosted runners and GitHub Pages tooling.
- [Awesome Craft GTA6](https://github.com/EdisonTKPcom/Awesome-Craft-GTA6) - A curated list of open-source tools around Grand Theft Auto, centred on the GTA V and RAGE-engine ecosystem that later GTA VI PC tooling may build on, including script hooks and SDKs, FiveM and roleplay frameworks, RAGE asset tools, map and data projects, loaders and learning material.
- [Awesome Craft Hardware](https://github.com/EdisonTKPcom/Awesome-Craft-Hardware) - A curated list of open-source tools for PCB, FPGA, ASIC and chip design.
- [Awesome Craft Hyperliquid](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperliquid) - A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem.
- [Awesome Craft Hyperloop](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperloop) - A curated list of open-source hyperloop student-pod software, control and BMS firmware, levitation and propulsion models, and related simulation tools.
- [Awesome Craft ImageGen](https://github.com/EdisonTKPcom/Awesome-Craft-ImageGen) - A curated list of open-source image generation tools, including open models, local UIs, libraries, LoRA trainers, ControlNet and editing, upscaling, ComfyUI node packs, and serving and acceleration.
- [Awesome Craft Jarvis](https://github.com/EdisonTKPcom/Awesome-Craft-Jarvis) - A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory.
- [Awesome Craft macOS](https://github.com/EdisonTKPcom/Awesome-Craft-macOS) - A curated list of open-source macOS apps and tools, including window managers, menu bar utilities, launchers, package managers, terminals, system utilities, media tools, virtualization, Swift development and privacy tools.
- [Awesome Craft Malaysia](https://github.com/EdisonTKPcom/Awesome-Craft-Malaysia) - A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately.
- [Awesome Craft Mars](https://github.com/EdisonTKPcom/Awesome-Craft-Mars) - A curated list of open-source tools and open data for Mars missions and settlement planning.
- [Awesome Craft Microsoft365](https://github.com/EdisonTKPcom/Awesome-Craft-Microsoft365) - A curated list of open-source tools for Microsoft 365, including Microsoft Graph SDKs and CLI, PnP tooling, Teams and SharePoint development, identity and Exchange utilities, and community samples.
- [Awesome Craft Monday](https://github.com/EdisonTKPcom/Awesome-Craft-Monday) - A curated list of open-source monday.com tools, including official SDKs and CLIs, the apps framework and examples, MCP servers, integrations, and self-hosted board and project-management alternatives.
- [Awesome Craft Neuralink](https://github.com/EdisonTKPcom/Awesome-Craft-Neuralink) - A curated list of open-source tools adjacent to intracortical brain-computer interfaces, including spike sorting, neural decoding, data standards and open recording hardware.
- [Awesome Craft Neuro](https://github.com/EdisonTKPcom/Awesome-Craft-Neuro) - A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology.
- [Awesome Craft Notion](https://github.com/EdisonTKPcom/Awesome-Craft-Notion) - A curated list of open-source Notion tools, including official SDKs, MCP servers, exporters, renderers and self-hosted wiki and workspace alternatives.
- [Awesome Craft PersonalFinance](https://github.com/EdisonTKPcom/Awesome-Craft-PersonalFinance) - A curated list of open-source personal-finance tools, including budgeting and money trackers, plain-text and double-entry bookkeeping, investment and portfolio trackers, mortgage and housing calculators, shared expenses, tax helpers and rental management.
- [Awesome Craft QuantumComputing](https://github.com/EdisonTKPcom/Awesome-Craft-QuantumComputing) - A curated list of open-source quantum computing tools, including SDKs, simulators, compilers, error-correction libraries, quantum chemistry packages and learning repositories.
- [Awesome Craft Robotics](https://github.com/EdisonTKPcom/Awesome-Craft-Robotics) - A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware.
- [Awesome Craft Salesforce](https://github.com/EdisonTKPcom/Awesome-Craft-Salesforce) - A curated list of open-source tools for Salesforce development, including CLI and DX tools, Lightning Web Components, Apex frameworks, DevOps and CI, data tools, client libraries and AI integrations.
- [Awesome Craft SAP](https://github.com/EdisonTKPcom/Awesome-Craft-SAP) - A curated list of open-source tools for SAP landscapes, including ABAP tooling, CAP plugins, OpenUI5 and Fiori tools, BTP SDKs, connectors, testing, CI/CD and community samples.
- [Awesome Craft SecondBrain](https://github.com/EdisonTKPcom/Awesome-Craft-SecondBrain) - A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs.
- [Awesome Craft Solana](https://github.com/EdisonTKPcom/Awesome-Craft-Solana) - A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries.
- [Awesome Craft Space](https://github.com/EdisonTKPcom/Awesome-Craft-Space) - A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more.
- [Awesome Craft Spark](https://github.com/EdisonTKPcom/Awesome-Craft-Spark) - A curated list of open-source natural-language prompt-to-app builders in the spirit of the retired GitHub Spark, including local and in-browser builders, self-hosted builder platforms, artifact and UI generators, archived legacy generators, and the sandboxes and runtimes they run on.
- [Awesome Craft Starlink](https://github.com/EdisonTKPcom/Awesome-Craft-Starlink) - A curated list of open-source tools for Starlink and other LEO satellite internet systems.
- [Awesome Craft Steam](https://github.com/EdisonTKPcom/Awesome-Craft-Steam) - A curated list of open-source tools around the Steam platform and PC gaming, including Proton and Wine compatibility, Steam Deck and SteamOS, library tools, Steamworks wrappers, the Steam Web API, dedicated servers, workshop modding and overlays.
- [Awesome Craft UFO](https://github.com/EdisonTKPcom/Awesome-Craft-UFO) - A curated list of open-source tools for sky observation and UAP-related data work, including all-sky cameras, meteor and fireball detection, aircraft and satellite identification, and planetarium software.
- [Awesome Craft Video](https://github.com/EdisonTKPcom/Awesome-Craft-Video) - A curated list of open-source video-making tools, including programmatic video, short-video automation, captions, FFmpeg tooling, cutting and assembly, screen recording and motion-graphics runtimes.
- [Awesome Craft VideoGen](https://github.com/EdisonTKPcom/Awesome-Craft-VideoGen) - A curated list of open-source video generation tools, including open text-to-video and image-to-video models, portrait animation, ComfyUI video workflows, video LoRA training, interpolation and upscaling, acceleration and evaluation.
- [Awesome Craft Web3](https://github.com/EdisonTKPcom/Awesome-Craft-Web3) - A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure.


## Star history

[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/Awesome-Craft-HomeRobot&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/Awesome-Craft-HomeRobot&Date)

## Contributing

Contributions welcome! Read the [contribution guidelines](contributing.md) first.

<div align="center">

If this list helped you find a tool, give it a ⭐ so others can find it.

</div>
