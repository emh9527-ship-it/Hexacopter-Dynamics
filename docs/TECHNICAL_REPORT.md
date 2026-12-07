# Hexacopter Propeller: Fixed-Axis Rigid-Body Kinematics

## Objective
Use a student-modeled six-propeller hexacopter to study the rigid-body motion
of one propeller at a prescribed constant speed of **100 RPM**. The airframe is
assumed stationary. SolidWorks demonstrates motion; Python computes independent
position, velocity, and acceleration results.

## CAD system and selected points
The full system consists of a central frame, six arms/motor mounts, and six
propellers. For a simple but representative Dynamics problem, only one rotor
is driven and the remaining airframe is fixed.

- **O:** hexacopter center; helpful reference for overall configuration
- **A:** driven propeller's shaft center, a stationary point in the fixed frame
- **B:** chosen blade-tip point, which moves in a circle around A

The shaft center is chosen because it is the fixed pivot and removes
translational velocity/acceleration terms. The blade tip is chosen because
its distance from the shaft makes its tangential velocity and inward
acceleration readily observable.

## Reference frames
- **N:** a fixed right-handed frame originating at A; local x-y lie in the
  propeller's rotation plane, with z along the rotation shaft
- **R:** a rotating frame with the same origin A; its x' direction points
  from A toward B, and it rotates about z with the propeller
- **O-frame (optional):** fixed at the central fuselage; because the fuselage
  and A are stationary, adding the constant vector from O to A does not
  change the blade-tip velocity or acceleration

The axis labeling above is chosen for the mathematical analysis. It need not
match SolidWorks' global axis labels; confirm the mapping if comparing
component-wise results to CAD exports.

## Geometry: important perpendicular-distance correction
A screenshot of the SolidWorks measurement gave displacement components
**214.63 mm, 93.15 mm, and 9.53 mm**, and a total three-dimensional
distance of approximately **234.16 mm** between selected points.

For the analysis below, the first two components are **assumed in the rotor
plane** and the 9.53 mm component **along the shaft**. The perpendicular
rotation radius is therefore:

    r = sqrt((0.21463 m)^2 + (0.09315 m)^2)
      = 0.233972 m

The 234.16 mm straight-line distance is *not* automatically the rotational
radius. If the actual shaft axis in SolidWorks points in a different direction,
reidentify the in-plane components and update the constants in the script.
The screenshot alone does not definitively establish the shaft-axis mapping.

## Assumptions
1. Propeller is rigid; shaft center A does not translate.
2. Shaft speed is constant at 100 RPM throughout the studied interval.
3. Blade tip B is fixed in the rotating propeller.
4. No vibration, deformation, blade flex, aerodynamic loading, or motor startup
   is included. This is **kinematics**, not a torque or flight-dynamics solution.
5. Positive angular velocity is counterclockwise when viewed along +z.
   Reverse the sign for clockwise rotation.

## Dynamics equations
Angular velocity:

    omega = (100 rev/min) (2*pi rad/rev) / (60 s/min)
          = 10.471976 rad/s

Angular acceleration: alpha = d(omega)/dt = 0 rad/s².

Define the initial blade-tip angle by theta0 = atan2(0.09315, 0.21463),
approximately 23.461 degrees. Then

    theta(t) = theta0 + omega*t
    r_B/A(t) = r*cos(theta(t))*i + r*sin(theta(t))*j
    v_B(t)   = omega cross r_B/A
             = -r*omega*sin(theta(t))*i + r*omega*cos(theta(t))*j
    a_B(t)   = alpha cross r_B/A + omega cross (omega cross r_B/A)
             = -r*omega^2*cos(theta(t))*i - r*omega^2*sin(theta(t))*j

Because A is stationary, v_A = 0 and a_A = 0.
The speed magnitude is constant and tangential:

    |v_B| = r*|omega| = 2.45015 m/s

Acceleration has no tangential component at constant omega and points inward:

    |a_B| = r*omega^2 = 25.65792 m/s²

The period is T = 2*pi/|omega| = 0.600 s per revolution.
At 5.0 s, the commanded rotation is 8.333 revolutions.
These numerical values are predictions from the assumed model, not
independent measurements of video frames.

## Simulation and reproducibility
The student created a SolidWorks Motion Study with a single propeller
rotating about its own shaft at 100 RPM while the rest of the assembly
remains stationary. The separately exported animation documents the CAD
motion. In Python, a simplified rigid rotor demonstrates the same prescribed
angular speed and produces:
- time histories of position, velocity, acceleration components
- a circular tip path
- a GIF of a two-blade rotor at the same RPM
- a CSV of time samples

Run:

    python -m pip install -r requirements.txt
    python simulation/propeller_kinematics.py --output results
    python -m unittest discover -s simulation

## Interpretation and limitations
- B moves in a circular path about fixed point A.
- Its speed remains constant even though its velocity components vary.
- Its acceleration is not zero, because velocity direction is changing.
- The acceleration vector points toward A and has magnitude r*omega².
- The simplified script uses a straight schematic blade; it does not
  reproduce the real SolidWorks blade surfaces or all six motors.
- This is not a helicopter flight dynamics or thrust prediction.

## Submission check
Before final submission, verify that the final SolidWorks assembly, ALL
referenced SLDPRT part files (Pack and Go is recommended), the STEP export,
and the final 30 FPS AVI are actually stored in the repository. Check that
the measured shaft axis agrees with the stated in-plane radius.

## AI acknowledgement
See [AI_USAGE.md](AI_USAGE.md) for prompt examples and a record of AI assistance.
