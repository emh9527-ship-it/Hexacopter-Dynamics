# Hexacopter Dynamics — Propeller Fixed-Axis Rotation

Dynamics extra-credit project using a student-created SolidWorks hexacopter with six propellers. **One propeller rotates at 100 RPM about its shaft; the airframe and other rotors are stationary.** The project demonstrates rigid-body kinematics, not aerodynamic flight dynamics.

## Project and grading requirements

| Requirement | How it is addressed |
|---|---|
| Dynamic system and CAD | Hexacopter made in SolidWorks; native assembly and STEP export |
| Two or more points and frames | O (airframe center), A (stationary propeller hub), B (blade tip) |
| Dynamics | Relative position, velocity, acceleration and angular speed |
| Simulated motion about an axis | SolidWorks 100 RPM rotary motor, plus independently generated Python GIF |
| GitHub documentation | This README, code, technical report, AI use documentation |

![Student-created hexacopter](figures/hexacopter_top_view.webp)

![Selected points and frames](figures/reference_frames.svg)

## Points and frames

**O** is the hexacopter body center and a convenient fixed global origin. **A** is the driven motor shaft center; it is fixed, so its velocity and acceleration vanish. **B** is the tip of a blade, selected because it undergoes easily observed circular motion. **N** is fixed at A with x and y in the rotation plane and z along the shaft. **R** is attached to the propeller, with x' along AB. The chosen frame labels are local analysis labels; they need not match SolidWorks global X/Y/Z.

## Geometry and assumptions

A SolidWorks measurement image gives component differences of **214.63 mm**, **93.15 mm**, and **9.53 mm**, with a 3D length of approximately **234.16 mm**. For the model, assume the first two components are in the rotor plane and the 9.53 mm component is along its axis. Then the **perpendicular rotation radius** is:

r = sqrt(0.21463² + 0.09315²) = **0.233972 m**.

The 234.16 mm three-dimensional distance should not be substituted for the perpendicular rotation radius. The shaft-axis mapping must be checked against SolidWorks before final submission.

The rotor is rigid; hub A and the body stay fixed; speed is a prescribed constant 100 RPM; angular acceleration is zero; aerodynamic loads, motor torque, startup, and flexible deformation are neglected.

## Equations and results

Omega = 100(2 pi / 60) = **10.471976 rad/s**, and alpha = 0 rad/s².

Define theta(t) = theta0 + omega t, with theta0 = atan2(0.09315, 0.21463). The relative position, velocity, and acceleration in the fixed frame are:

- **Position:** r_B/A = r cos(theta) i + r sin(theta) j
- **Velocity:** v_B = -r omega sin(theta) i + r omega cos(theta) j
- **Acceleration:** a_B = -r omega² cos(theta) i - r omega² sin(theta) j

These follow from v_B = v_A + omega cross r_B/A and a_B = a_A + alpha cross r_B/A + omega cross (omega cross r_B/A), with v_A = a_A = alpha = 0.

| Metric | Model prediction |
|---|---:|
| Blade-tip radius (assumed in-plane distance) | 0.233972 m |
| Blade-tip speed | **2.45015 m/s** |
| Inward centripetal acceleration | **25.65792 m/s²** |
| Angular acceleration | 0 rad/s² |
| Period | **0.600 s/revolution** |
| Revolutions during 5 seconds | **8.333** |

At constant speed, velocity changes direction continuously, producing inward acceleration. The numerical values are model predictions, not frame-by-frame measurements of the SolidWorks AVI.

## Simulation and figures

The student created a SolidWorks Motion Study using a rotary motor on one propeller shaft. The model-based Python animation is schematic: it shows a two-blade rigid rotor with the same imposed speed, **not the original curved SolidWorks propeller**.

[Original SolidWorks motion video](simulation/solidworks_100rpm.avi)

![Kinematic animation](figures/rotor_kinematics.gif)

![Time histories](figures/kinematics_plots.png)

![Blade-tip path](figures/tip_path.png)

### How to reproduce Python results

Install Python 3.9+ and run these commands from the repository root:

    python -m pip install -r requirements.txt
    python simulation/propeller_kinematics.py --output results
    python -m unittest discover -s simulation

The code writes numerical output to results/kinematics.csv, graphics to results/kinematics_plots.png and results/tip_path.png, and an animation to results/rotor_kinematics.gif. To reverse spin direction, add --rpm -100.

## Repository contents

- cad/ — original SolidWorks assembly, corresponding part files, and STEP model
- simulation/solidworks_100rpm.avi — user's exported 30 FPS animation
- simulation/propeller_kinematics.py — independent Python mathematics and GIF generation
- simulation/test_kinematics.py — mathematical sanity checks
- figures/ — diagrams, CAD screenshots, and generated visual output
- docs/TECHNICAL_REPORT.md — mathematical derivation and discussion
- docs/AI_USAGE.md — disclosure of tool use and representative prompts
- requirements.txt — Python dependencies

**Pack and Go archive:** [Download the complete SolidWorks ZIP](cad/Assem2.zip). This archive was uploaded by the student; verify it contains the assembly and all referenced `.SLDPRT` components before submission.

**Native CAD note:** SolidWorks assembly files often need referenced SLDPRT files. The student should provide a SolidWorks Pack and Go ZIP or all referenced parts in cad/parts/ so that the assembly opens on a different machine.

## Conclusion

For the assumed perpendicular radius, a 100 RPM fixed-axis rotor produces approximately **2.45 m/s blade-tip speed** and **25.66 m/s² inward acceleration**. The CAD Motion Study visualizes physical rotation, while the analytical Python model illustrates the time-varying vectors.

## AI disclosure

The student selected and modeled the system, created the SolidWorks Motion Study, assigned its 100 RPM speed, and measured geometry. ChatGPT assisted with deriving equations, creating Python code, and documenting the project. Details: [AI usage and example prompts](docs/AI_USAGE.md).

**Submission verification:** Confirm that CAD, screenshots, Python-generated figures, and the original AVI are really present (not just linked above), review axis alignment and equations, and test the repository on a new machine.
