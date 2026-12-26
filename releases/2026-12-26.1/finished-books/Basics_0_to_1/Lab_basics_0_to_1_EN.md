---
title: "The laboratory from 0 to 1"
subtitle: "Nuclei, vacuum, high voltage, ion traps, detectors, electronics and control, for everyone who starts in an ion-beam laboratory"
author: "Basics book for Zhuang Ge's laboratory"
cover: "figures/labmap_en.png"
date: "Edition of 25 December 2026"
lang: en-GB
---

# How to use this book {#start}

This book explains what the machines in an ion-beam laboratory do, why they are built that way, and what you do with them at the bench. It starts at zero: school physics is enough. The *EPICS manual* (`EPICS_lab_manual_EN`) then shows how to wire and control them.

Every chapter has the same parts:

- **The idea**, in words and a picture.
- **The formula you need**, with a worked number.
- **At the bench**: what to do and what to look at.
- **When it goes wrong**: signs, causes and actions.
- **Try it**: exercises. The answers are in chapter 16.

![The way of an ion through the laboratory. Each chapter of this book is one or two boxes of this picture.](figures/labmap_en.png)

## Where the numbers come from

All plots were calculated for this book with `books/plots.py`. The numbers behind each curve are in `books/data/`. Change a value at the top of a function, run it again and see what happens. The nuclear masses are from the AME2020 table.

The pictures marked OpenStax, Arduino, Raspberry Pi, EPICS or Phoebus come from openly licensed sources on the internet. The licence stands under each picture, and the full list is in [chapter 17](#credits).

## Units used every day

| Quantity | Unit | Remember |
|---|---|---|
| Pressure | mbar | 1 mbar = 100 Pa = 0.75 Torr; air is about 1000 mbar |
| Energy | electronvolt, eV | what one elementary charge gains across 1 V |
| Mass | atomic mass unit, u | 1 u = 931 494.10 keV/c² |
| Current | picoampere, pA | 1 pA of singly charged ions = 6.24 million ions per second |
| Magnetic field | tesla, T | trap magnet 7 T; a fridge magnet is about 0.005 T |
| Time | µs, ns, ps | light travels 30 cm in 1 ns; a signal in a cable about 20 cm |

## Safety: read this before the first day {#safety}

Five things in this laboratory can kill or injure: **high voltage, radiation, compressed and cold gas, strong magnets, and crushing or heavy parts**. The book explains each one where it appears. Four rules hold everywhere:

1. Work only on what you were trained for, and never alone on high voltage.
2. An interlock is never bypassed to save time. If it stops you, find out why.
3. Software is not a safety device. A screen that says "0 V" can be wrong. Measure and earth.
4. If you are not sure, stop and ask. Nobody is ever blamed for asking.

# Nuclei and why we weigh them

## The idea

A nucleus is made of $Z$ protons and $N$ neutrons. Together they are the mass number $A = Z + N$. The element depends only on $Z$. Nuclei with the same $Z$ and different $N$ are *isotopes*. Nuclei with the same $A$ are *isobars*: they have almost the same mass, and separating them is the main work of a trap laboratory.

![Part of the chart of nuclides. Each square is one nucleus; the colour gives its half-life. Picture: OpenStax, University Physics 3, CC BY-NC-SA 4.0.](pictures/openstax_nuclides.png){width=92%}

A nucleus weighs **less** than its parts. The missing mass is the energy that holds it together, the *binding energy*:

$$B = \left(Z\,m_\mathrm{H} + N\,m_\mathrm{n} - m_\mathrm{atom}\right)c^2$$

![To take a nucleus apart you must add its binding energy. The separate parts are heavier. Picture: OpenStax, University Physics 3, CC BY-NC-SA 4.0.](pictures/openstax_binding.png){width=75%}

So a mass measurement tells you how strongly a nucleus is bound. That is needed to understand shell closures, the energy of decays, and how stars make the heavy elements.

![Left: all 2548 nuclei with measured mass, apart from the hydrogen atom and the neutron. Dotted lines mark the magic numbers 20, 28, 50, 82 and 126. Right: the best bound nucleus for every mass number. Nickel-62 holds the record. Calculated from AME2020.](figures/nuclides_en.png)

## How exact must it be?

A nucleus with $A = 100$ has a mass of about 93 GeV/c². Nuclear structure shows in differences of about 100 keV, and some questions need 1 keV or better.

| Question | Needed | Relative, at A = 100 |
|---|---|---|
| Which shell closes here? | 100 keV | $1\times10^{-6}$ |
| How does the r-process run? | 10–100 keV | $10^{-7}$ to $10^{-6}$ |
| Which decay has a very small energy? | 1 keV or less | $1\times10^{-8}$ |

One part in $10^8$ is like weighing a 100-tonne aircraft and noticing 1 gram.

## Half-lives set the clock

Radioactive nuclei disappear while you work with them. After the time $t$ a fraction $2^{-t/T_{1/2}}$ is left.

![How many ions survive the time in the machine. With a half-life of 100 ms and half a second in the machine, only 3 % are left.](figures/survival_en.png){width=85%}

This is why everything after the target must be fast. It is also why the measurement method depends on the nucleus: an MR-TOF needs about 10 ms, a Penning trap 100 ms to a few seconds.

## At the bench

- Before every experiment, write down for each isobar of your mass: the half-life, the expected rate and the mass difference to its neighbours.
- Always have a well known *reference* ion close in mass. You never measure a mass, only a ratio to the reference.

## When it goes wrong

| Sign | Often the cause |
|---|---|
| Everything measured is shifted by the same amount | wrong reference ion, or one electron forgotten: an ion is lighter than its atom by $m_\mathrm{e}$ (511 keV) per charge |
| A peak where nothing should be | a molecule, such as an ion with water or oxygen attached, or a doubly charged ion with twice the mass |

## Try it

1. A nucleus has a half-life of 50 ms. The cycle takes 200 ms. What fraction survives?
2. You want 1 keV at $A = 133$. What relative precision is that?

# Making radioactive ions

## The idea

A beam from an accelerator hits a thin target. Nuclei react: they fuse, lose a few particles, or split. The products fly out of the target into a small chamber filled with clean helium, the *gas cell*. There they lose their energy in collisions. Many keep one positive charge, because helium holds its electrons tighter than any other atom and does not give one away. The gas flow carries them through a small hole.

This method is called IGISOL: *ion guide isotope separator on-line*. Its strengths are speed (milliseconds) and that it works for every element, because no hot target has to evaporate the atoms.

![From the target to the beam. The helium must be pumped away behind the hole while the ions are held by the RF rods.](figures/ionguide_en.png)

## The accelerator

A cyclotron bends the particles in a magnetic field, so that they pass the same accelerating gap again and again. The time for one turn does not depend on the energy as long as the particle is slow compared with light. This makes the cyclotron possible. The same fact makes the Penning trap possible, as chapter 9 shows.

![A cyclotron. The particles gain energy at each crossing of the gap and spiral outward. Picture: OpenStax, University Physics 2, CC BY-NC-SA 4.0.](pictures/openstax_cyclotron.png){width=70%}

## Fission gives many nuclei at once

When uranium splits, it makes two pieces of unequal mass. This is a rich source of nuclei with too many neutrons.

![Fission products of uranium-235 with slow neutrons: two humps, near A = 95 and A = 137. With a proton beam the valley in the middle is filled much more. Picture: OpenStax, University Physics 3, CC BY-NC-SA 4.0.](pictures/openstax_fission.png){width=45%}

## Why the gas must be so clean

A one in a million impurity sounds small. But each ion makes about a million collisions while it travels through the gas cell, so it meets that impurity about once. It may lose its charge or pick up a water molecule. Then it is lost or appears at the wrong mass. This is the reason for the cold traps and the getter in the gas system.

## The number that sizes the pumps

Gas streams through a hole into vacuum at the speed of sound. For helium at room temperature and a hole of 1 mm diameter the flow is 0.445 litres per second, *at the pressure of the cell*. With 200 mbar in the cell this is 89 mbar·l/s. A pump that shall hold $10^{-2}$ mbar behind the hole would need

$$S = \frac{89\ \text{mbar·l/s}}{10^{-2}\ \text{mbar}} = 8900\ \text{l/s}$$

That is a big pump. So one uses several stages (chapter 6).

## At the bench

- Start the pumps first, then the gas. Stop the gas first, then the pumps.
- Bake and flush new gas lines. One litre of air left in the line spoils days of work.
- Helium in a closed room pushes the oxygen out. A person faints without warning. Use an oxygen monitor.

## When it goes wrong

| Sign | Look first at |
|---|---|
| Count rate falls slowly over hours | purity: is the getter hot, are the cold traps full of liquid nitrogen? |
| Many counts at mass +16, +18, +32 | oxygen or water in the gas |
| Rate falls suddenly | target window or beam position |

## Try it

1. The hole gets a diameter of 1.2 mm. How much more gas flows?
2. An ion of mass 100 appears at 118. What happened?

# Charged particles in fields

## The idea

An electric field changes the **energy** of an ion. A magnetic field changes only its **direction**. That single sentence explains nearly every device on the beamline.

$$\vec F = q\left(\vec E + \vec v\times\vec B\right)$$

![Between two plates the field is even: the lines of equal voltage are parallel. At the edges it bulges. Picture: OpenStax, University Physics 2, CC BY-NC-SA 4.0.](pictures/openstax_plates.png){width=26%}

## Energy and speed

An ion with one charge that falls through 30 000 V has 30 keV, whatever its mass. Its speed is

$$v = \sqrt{\frac{2qU}{m}}$$

For $A = 100$ and 30 kV this is 241 km/s. It needs 42 µs for a 10-metre beamline. A heavier ion is slower by the square root of the mass. That is the whole principle of a time-of-flight measurement.

Two results follow that surprise beginners:

- Electrostatic devices (lenses, deflectors) work the same for **all masses**, because force and stiffness both scale with the energy.
- Only a **magnet** or a **time measurement** can tell masses apart.

## In a magnetic field: circles

![A magnetic field pulls the moving charge sideways, so it runs in a circle. Picture: OpenStax, University Physics 2, CC BY-NC-SA 4.0.](pictures/openstax_circle.png){width=50%}

$$r = \frac{mv}{qB} \qquad\qquad \nu_c = \frac{1}{2\pi}\,\frac{qB}{m}$$

The radius depends on the speed. The *cyclotron frequency* $\nu_c$ does not.

![Left: bending radius at 30 keV. Right: cyclotron frequency. An ion of A = 100 at 7 T turns 1.075 million times per second.](figures/magnet_en.png)

![If the ion also moves along the field, the circle becomes a helix. The field does not stop this motion. Picture: OpenStax, University Physics 2, CC BY-NC-SA 4.0.](pictures/openstax_helix.png){width=38%}

## The dipole magnet: the first choice of mass

All ions have the same energy after extraction, so the radius depends only on the mass. A slit at the right place lets one mass number pass. The resolving power of such a magnet is about 500. That is enough to choose $A$, but not to separate isobars.

![Principle of a magnetic mass spectrometer: crossed fields first select one speed, then the magnet sorts by mass. Picture: OpenStax, University Physics 2, CC BY-NC-SA 4.0.](pictures/openstax_massspec.png){width=60%}

## At the bench

- To set a new mass, scale the field: $B_2 = B_1\sqrt{m_2/m_1}$. Then scan a small range around it and keep the best point.
- Iron remembers. Always come to the setpoint **from the same side**, or cycle the magnet first. Otherwise the same current gives a different field.
- Read the field with a probe, not the current of the supply.

## When it goes wrong

| Sign | Cause |
|---|---|
| Mass scale shifted after a power cut | hysteresis: cycle the magnet |
| Field drifts for an hour after a change | the iron and the coil warm up: wait |
| Magnet supply trips | cooling water flow; look at the flow switch before anything else |

## Try it

1. The magnet is set for $A = 100$ at 0.5000 T. Which field for $A = 136$?
2. How long does $A = 25$ at 30 keV need for 10 m?

# Ion optics: keeping the beam together

## The idea

A beam wants to grow. Ions start with different directions and push each other apart. Lenses bend them back toward the axis. There are four kinds of electrode, and you will find them on every panel:

| Name | Job | Usual voltages |
|---|---|---|
| Einzel lens | focuses in both directions, does not change the energy | middle tube 60–80 % of the beam voltage |
| Quadrupole | focuses in one direction, spreads in the other; used in pairs or groups of three | ± a few hundred volts to 1 kV |
| Steerer (deflector) | moves the beam left, right, up, down | ± up to a few hundred volts |
| Bender | turns the beam by a fixed angle | set by the geometry and the beam energy |

![An einzel lens, calculated from the field equation. The ions are slowed in the middle and pushed to the axis. With 800 V the focus is at 82 to 87 mm: the outer rays cross earlier than the inner ones. This is the spherical error of every lens.](figures/einzel_en.png)

Look at the lower picture again. The ions far from the axis focus too early. The lesson for the bench: **keep the beam small and in the middle of every lens**. No voltage can repair a beam that runs along the edge.

## Emittance: the quality of a beam

Size alone says little: any beam can be made small for a moment. What cannot be changed by lenses is the product of size and angle spread, the *emittance*. Lenses only trade one for the other. Only cooling (chapter 8) makes the emittance smaller.

Emittance falls with energy: at higher speed the same sideways motion is a smaller angle. A beam that fits well at 30 keV can be too big when it is slowed to 100 eV.

## At the bench: how to tune a beamline

1. Put in the first Faraday cup. Read the current and write it down.
2. Tune **only** the electrodes before this cup, one at a time, for more current.
3. Then the next cup, and so on. Never tune with a detector three sections further on.
4. Steerers first with the lens at two different settings: if the spot **moves** when you change the lens, the beam is not in its middle. Steer until it only changes size.
5. When you have the best values, save a snapshot. Tomorrow starts from there.

The program does step 2 for you: *Scan* for one value, *Map* for two, *Tune* for several together (EPICS manual, chapter "Daily operation").

## When it goes wrong

| Sign | Cause |
|---|---|
| Transmission slowly gets worse over days | insulators charge up, or a surface gets dirty |
| All steerers stand at their limits | something is mechanically out of line: do not correct with voltage |
| Beam flickers with 50 Hz | ripple on a supply or a ground loop (chapter 13) |

## Try it

1. You change the beam energy from 30 to 20 keV. What happens to the right lens voltages?
2. Why does a quadrupole never come alone?

# Vacuum {#vacuum}

## The idea

In air an ion flies 0.07 µm before it hits a molecule. In the beamline it must fly many metres, in an MR-TOF half a kilometre or more. So we remove the gas.

![Mean free path and the time until a clean surface is covered with one layer of gas, for nitrogen at 20 °C.](figures/vacuum_en.png)

| Pressure | Name | Free path in nitrogen | Where |
|---|---|---|---|
| 1000 mbar | air | 0.07 µm | room |
| 1 mbar | rough | 0.07 mm | after a scroll pump |
| $10^{-3}$ mbar | fine | 7 cm | before a turbo pump |
| $10^{-6}$ mbar | high | 67 m | beamline |
| $10^{-8}$ mbar | high | 6.7 km | MR-TOF, traps |

Even at $10^{-6}$ mbar there are 25 billion molecules in each cubic centimetre. "Empty" is only a word.

## Pumps and gauges

No pump covers the whole range, and neither does a single kind of gauge.

![Working ranges. A turbo pump cannot push against air: it needs a second pump behind it.](figures/ranges_en.png)

- **Scroll or diaphragm pump**: takes the air away, down to about $10^{-2}$ mbar.
- **Turbo pump**: blades as fast as a bullet hit the molecules downwards. Never vent it at full speed, never move it while it runs.
- **Pirani gauge**: a hot wire that gas cools. It depends on the kind of gas: for helium the reading is wrong.
- **Cold cathode gauge**: high voltage and a magnet make a small discharge; its current shows the pressure. At very low pressure it may take minutes to start.

![Voltage of two common gauges against pressure. A reading below 0.5 V is not a very good vacuum: it is a broken cable.](figures/gauges_en.png){width=85%}

## Differential pumping

How can 200 mbar of helium and $10^{-6}$ mbar live 1 metre apart? With small holes and a pump between each pair.

![Differential pumping. Pressures are examples.](figures/pumping_en.png)

$$p_2 = \frac{C}{S_2}\;p_1$$

$C$ is the conductance of the hole and $S_2$ the pump speed behind it, both in litres per second. A stage with $C = 1$ l/s and $S = 1000$ l/s lowers the pressure a thousand times.

## Pumping down: patience and clean hands

![Calculated for a 100-litre steel chamber, 10 l/s roughing and 300 l/s turbo. The air is gone after two minutes. After that, only the gas that leaves the walls counts.](figures/pumpdown_en.png){width=85%}

After the first minutes you no longer pump air but **water from the walls**. This is why a chamber opened on a rainy day needs a night, why we heat ("bake") it, and why we wear gloves: one fingerprint gives off gas for days.

## Flanges

![Two kinds of joint, cut open.](figures/flanges_en.png)

## At the bench: finding a leak

1. Close the valve to the pump and watch the pressure. A **leak** rises in a straight line. **Gas from the walls** rises quickly, then slower.
2. Spray a little helium from top to bottom, one joint at a time, with a leak detector connected. Helium rises, so start at the top.
3. For a rough leak, alcohol on the joint changes the pressure reading. Not near anything hot.
4. Check the last thing somebody touched. It is nearly always that.

## When it goes wrong

| Sign | Cause |
|---|---|
| Stops at $10^{-2}$ mbar | turbo not at speed, or a big leak |
| Stops at $10^{-5}$ mbar | small leak, or water: bake, or wait a night |
| Gauge shows a wonderful $10^{-11}$ | gauge is off or did not start |
| Pressure jumps when a motor moves | leaking feedthrough |

## Try it

1. A hole with 0.5 l/s separates $10^{-2}$ mbar from a chamber with a 500 l/s pump. What pressure do you expect there?
2. A gauge of type PKR shows 3.2 V. What is the pressure? Use $p = 10^{1.667\,U-11.33}$ mbar.

# High voltage {#hv}

## The idea

We need high voltage because the energy of an ion is simply charge times voltage. The voltage itself is easy to make. The work is to keep it **where it belongs**, **stable**, and **away from people**.

## When does it spark?

![Breakdown voltage in air after Paschen's law. The lowest point is near 300 V at 1 mbar·cm. This is a guide: sharp edges and dirt make it worse.](figures/paschen_en.png){width=82%}

The curve has a valley. Near 1 mbar, 300 V are enough for a discharge across 1 cm. So the most dangerous moment for your electronics is **while pumping down or venting**. This is why the control system switches the high voltage off when the pressure rises.

In dry air at normal pressure use at least 1 cm for each 10 kV between smooth, round parts, and much more along a surface: dust and moisture make a path there.

## The platform: 30 000 V as the new zero

The ion source or the RFQ stands on a platform that is lifted to 30 kV. Everything on it works normally, as in a car standing on a hill. Only the way there needs care: power comes through an isolation transformer, data through glass fibre.

![A high-voltage platform. No copper wire may go from the platform to the ground.](figures/platform_en.png)

## Stability decides the resolution

![Left: a voltage change moves the mass. If all voltages rise by 10 ppm, the mass moves by 10 ppm, which is already the line width of a good MR-TOF. Right: a normal voltmeter with 10 MΩ makes a high-voltage divider read too low.](figures/stability_en.png)

The flight time goes with $1/\sqrt U$. So

$$\frac{\Delta t}{t} = -\frac12\,\frac{\Delta U}{U}\qquad\text{and}\qquad \left|\frac{\Delta m}{m}\right| = \left|\frac{\Delta U}{U}\right|$$

**The voltmeter trap.** You check a supply with a 1000:1 divider and a hand-held meter, and find 0.5 % less than the supply says. Before you blame the supply, look at the right side of the figure: a 50 MΩ divider loaded with a 10 MΩ meter reads 0.50 % too low. Test it: change the meter to one with more than 10 GΩ input, or switch the supply between two values and see whether the *relative* error stays the same.

![Resistor colours. In a divider, use resistors made for high voltage and keep them at one temperature. Picture: OpenStax, University Physics 2, CC BY-NC-SA 4.0.](pictures/openstax_resistor.png){width=60%}

## At the bench: safe work with high voltage

1. Switch off, wait, **earth with the stick**, and leave the stick hanging on the part while you work.
2. A capacitor stays charged after switching off: 10 nF at 30 kV hold 4.5 J, a violent shock. Larger capacitors can kill.
3. One hand in the pocket. Never alone.
4. Above some kilovolts in vacuum, sparks and electrons make X-rays. Ask your radiation officer before you go higher than usual or change a glass window.
5. Raise the voltage in steps and watch the current. A new or vented chamber must be *conditioned*: small sparks burn the dirt away. Give it time.

## When it goes wrong

| Sign | Cause |
|---|---|
| Current rises slowly at constant voltage | dirty or damp insulator |
| Trips at the same voltage each time | a sharp edge or a hair across the gap |
| Readback differs from setpoint by a constant percentage | calibration, or a loaded divider |
| Readback follows the room temperature | normal; keep the rack closed and the air steady |

## Try it

1. A capacitor of 100 nF is charged to 5 kV. How much energy?
2. All voltages of the MR-TOF drift by 2 ppm. What is the mass shift at $A = 100$ in keV?

# Radio frequency, cooling and bunching {#rf}

## The idea

No fixed electric field can hold an ion in all directions: if it pushes inward from the sides, it pulls outward along the axis. The way out is to change the sign quickly. Four rods with alternating voltage push the ion in, then out, then in. Because the ion moves a little between the pushes, the inward ones win.

![An RFQ cooler and buncher. Left: rods in segments with a slope and a trap at the end. Right: the RF on the four rods.](figures/rfq_drawing_en.png)

## Stable or lost

Everything depends on one number:

$$q = \frac{4\,e\,V}{m\,r_0^2\,(2\pi f)^2}$$

$V$ is the amplitude on one pair of rods (the other pair has the opposite sign), $r_0$ the distance from the axis to a rod, $f$ the frequency. Without DC between the rods the motion is stable for $q$ between 0 and 0.908.

![The stability map of the quadrupole and two calculated ion paths.](figures/mathieu_en.png)

**Example.** 133 u, 200 V, 10 mm, 1 MHz gives $q = 0.147$. The ion swings slowly with $q f/\sqrt 8 = 52$ kHz. With the same setting, all masses below $133\times0.147/0.908 = 21.5$ u are lost. This is useful: hydrogen, helium and water ions (18 u) do not get through.

## Cooling with helium

![Calculated with an average friction: the big swing of a 133 u ion dies out in 0.05 mbar of helium. Right: more gas, faster cooling.](figures/rfq_en.png)

The swinging ion hits cold helium atoms and gives them its energy, like a pendulum in honey. After about a millisecond it has room temperature, whatever it was before. **This is the only place on the beamline where the emittance gets smaller.**

![The same thing with a weight in a liquid. Picture: OpenStax, University Physics 1, CC BY-NC-SA 4.0.](pictures/openstax_damped.png){width=55%}

At the end, the ions collect in a small trap. When the last electrode opens for some microseconds, they leave as one short bunch. Only bunches can be measured by time of flight or caught in a Penning trap.

## At the bench

- Tune in this order: helium pressure, RF amplitude, slope, then trap depth and opening time.
- Watch the **reflected power** of the amplifier. If it rises, the circuit is out of tune: a warm coil or a changed cable is enough.
- An RF voltage must be measured with a probe at the rods. The number on the generator says nothing about it.
- Too many ions in the trap push each other apart. Always test: does the result change when you use ten times fewer ions?

## When it goes wrong

| Sign | Cause |
|---|---|
| Light masses disappear | RF amplitude too high, or frequency too low |
| Heavy masses disappear | RF amplitude too low |
| Bunch is long in time | not enough cooling time or gas; trap too flat |
| Glow and trips | pressure too high for the RF voltage: see the valley in the Paschen curve |

## Try it

1. What is $q$ for 200 u at the same setting?
2. You double the frequency. What must the voltage be for the same $q$?

# The Penning trap: a scale made of a magnet {#penning}

## The idea

A strong magnetic field keeps the ion from moving sideways: it turns in circles. A weak electric field keeps it from running away along the axis. Now the ion can be held for seconds in empty space, and you count its turns. The frequency gives the mass:

$$\nu_c = \frac{1}{2\pi}\,\frac{qB}{m}$$

Nothing can be measured as exactly as a frequency. That is why this method is the most precise.

![A Penning trap. Left: electrodes and the potential along the axis. Right: the ring is cut into parts to drive the motion.](figures/penning_drawing_en.png)

## Three motions

The electric field changes the simple circle into three motions at once.

![The motion of one ion. For the first two pictures the frequencies were chosen closer together so that the eye can follow. The bars are the real values for A = 133.](figures/penning_en.png)

| Motion | Symbol | For A = 133, 7 T, 100 V | What it is |
|---|---|---|---|
| reduced cyclotron | $\nu_+$ | 807 078 Hz | fast small circle |
| axial | $\nu_z$ | 42 867 Hz | swing along the field |
| magnetron | $\nu_-$ | 1 138 Hz | slow drift around the centre |

Two rules connect them with the wanted $\nu_c$ = 808 217 Hz:

$$\nu_+ + \nu_- = \nu_c \qquad\qquad \nu_+^2 + \nu_z^2 + \nu_-^2 = \nu_c^2$$

The first holds in an ideal trap. The second holds even if the trap is slightly tilted or not perfectly round (Brown and Gabrielse).

![Your own SIMION calculation of the JYFLTRAP purification and precision traps: the potential near the centre is very close to a parabola, as needed for an axial frequency that does not depend on the amplitude.](pictures/own_wells.png){width=80%}

![The field of the 7 T magnet along the axis, with the places of the two traps (T1, T2), as used in your simulations.](pictures/own_field.png){width=80%}

## Two ways to read the frequency

**TOF-ICR.** An RF pulse with a frequency near $\nu_c$ turns the slow magnetron motion into the fast cyclotron motion. At the right frequency the ion gains the most energy, and arrives earliest at the detector. You scan the frequency and look for the shortest flight time.

![Left: energy gained against frequency for two pulse lengths. Right: resolving power. The line width is about 0.8 divided by the pulse length.](figures/toficr_en.png)

**PI-ICR.** Let the ion turn freely for a time $t$, then throw it on a position-sensitive detector. The angle of the spot tells how far it turned. Nuclei with slightly different mass drift apart, like two hands of a clock.

![Two states 100 keV apart at A = 100 and 7 T, calculated. The two spots separate after some tens of milliseconds.](figures/piicr_en.png)

PI-ICR needs less time than TOF-ICR for the same separation, and it uses every ion, not just the few near the resonance.

## From frequency to mass

Measure the reference, the unknown, the reference again. With $r = \nu_\mathrm{ref}/\nu_c$ for singly charged ions:

$$m = r\,(m_\mathrm{ref} - m_\mathrm{e}) + m_\mathrm{e}$$

The field $B$ cancels, as long as it did not change between the measurements. That is why the reference comes before **and** after.

**What precision can you expect?** With 1 s pulse, $\Delta\nu = 0.8$ Hz at $\nu_c = 1.07$ MHz gives a resolving power of 1.3 million. With 1000 ions the statistical error is roughly $1/(1.3\times10^6\cdot\sqrt{1000}) = 2.4\times10^{-8}$, or 2 keV at $A = 100$.

## At the bench

- Keep steel tools, keys, cards and pacemakers outside the marked line. A 7 T magnet pulls a spanner out of your hand and it does not let go.
- If the magnet *quenches*, cold helium gas fills the room. Leave at once, do not collect your things.
- The pressure in the helium vessel and the room temperature move the field. Record both with EPICS, next to the frequencies.
- Use few ions, one to five per shot. More ions shift the frequency. Always sort the data by the number of ions and look for a trend.

## When it goes wrong

| Sign | Cause |
|---|---|
| Line shape not symmetric | trap not aligned with the field, or damping by gas |
| Frequency depends on the number of ions | contaminating ions of another mass in the trap |
| Reference frequency drifts | helium pressure or temperature of the magnet; look at the EPICS trend |
| No ions at all | first the detector voltage, then the switching times, then the transfer electrodes |

## Try it

1. Calculate $\nu_c$ for $A = 100$, charge 2, at 7 T.
2. How long must two states 50 keV apart at $A = 100$ turn until they are 90° apart?

# MR-TOF: half a kilometre of flight in one metre {#mrtof}

## The idea

All ions get the same energy, so the light ones are faster. After a long way they arrive one after the other. To make the way long, two electrostatic mirrors send them back and forth hundreds of times. This is the *multi-reflection time-of-flight* mass separator.

![MR-TOF. Above: two mirrors and a drift tube. Below: the potential.](figures/mrtof_drawing_en.png)

$$t = a\sqrt{\frac{m}{q}} + b \qquad\qquad R = \frac{m}{\Delta m} = \frac{t}{2\,\Delta t}$$

$a$ and $b$ come from two known masses. With a flight time of 10 ms and a peak 50 ns wide, $R = 100\,000$.

## Time focus: why the mirrors have so many electrodes

Ions in a bunch do not have exactly the same energy. The fast ones would run ahead and the peak would get wider with every turn. In the mirror, the fast ones go deeper and take a longer way. With the right voltages both effects cancel.

![The simplest time focus. Three ions start at different places in an accelerating field. Those that start further back get more speed and catch up at one point, twice the distance behind the field.](figures/flight_en.png){width=85%}

The mirrors take this narrow point and bring it to the detector after the chosen number of turns.

## What can it separate?

![Left: the resolving power needed to separate neighbours with the same mass number, for all pairs with measured mass. Right: arrival times for A = 100 after 10 ms, calculated with AME2020 masses.](figures/isobars_en.png)

The median need between $A = 60$ and 200 is about 28 000. With $R = 100\,000$, 85 % of the neighbouring pairs are separated by at least one peak width. But look at molybdenum-100 and technetium-100 on the right: they are 9 ns apart and make one peak. For such pairs you need the Penning trap.

**Precision.** The peak position is known better than its width: $\sigma = \mathrm{FWHM}/(2.35\sqrt N)$. With $R = 100\,000$ and 100 ions at $A = 100$ this gives 40 keV.

## The usual traps in the data

- **Different turn numbers.** A light ion can overtake a heavy one by a full turn. Then a peak at the wrong place looks like a new nucleus. Measure again with one turn more or less: real isobars move together, others jump.
- **Voltage drift.** 10 ppm shift the peak by a full line width. Use a reference ion in the same spectrum.
- **Asymmetric peaks.** Real peaks have a tail. Fit the shape on a strong reference, then use the same shape for the weak peak.

## At the bench

1. First without turns: the bunch flies straight through. Find it, make it narrow.
2. Then one turn, two, ten. Change one mirror voltage at a time and note the peak width.
3. The outer mirror electrodes act most on the energy focus. The program *Map* shows two of them at once in colours.
4. Log the mirror voltages, the rack temperature and the room temperature together with every spectrum.

## When it goes wrong

| Sign | Cause |
|---|---|
| Peak gets wider with more turns | energy focus: tune the mirrors |
| Counts fall quickly with more turns | vacuum, alignment, or mirror lens voltage |
| Two peaks from one ion | ripple of a supply or a bad switch pulse |

## Try it

1. Flight time 15 ms, width 60 ns. What is $R$?
2. How far apart are two ions of $A = 100$ with a 5 MeV mass difference after 10 ms?

# Detectors: seeing single ions

## From strong to weak beams

| Beam | Use | Why |
|---|---|---|
| more than 1 pA (6 million/s) | Faraday cup | simple, absolute, cannot be damaged by the beam |
| 1 to 100 000 ions/s | MCP | one pulse per ion, sharp in time |
| radioactive ions, any rate | silicon or germanium detector | counts the decay, tells which nucleus |

## Faraday cup

![A Faraday cup. The negative ring keeps the electrons in: each one that escapes would be counted as another positive ion.](figures/cup_en.png)

At 1 pA, a moving cable makes more current than the beam. Use low-noise coaxial cable, fix it, and wait a few seconds after each range change. Note the reading **without** beam first and subtract it.

## MCP: the micro-channel plate

A thin glass plate with millions of fine holes. An ion hits the wall of a hole and frees some electrons; the voltage pulls them down the hole; they hit the wall again and free more. Two plates one after the other make about ten million electrons from one ion, in less than a nanosecond.

![Two plates with a delay line behind. The voltages are an example: follow the data sheet of your plates.](figures/mcp_drawing_en.png)

With a *delay line* behind the plates you also learn **where** the ion hit. The pulse runs to both ends of a wire. The time difference gives the position. PI-ICR needs this.

## Radiation

![What stops which radiation. Alpha: paper. Beta: some millimetres of metal. Gamma: only made weaker, by lead. Picture: OpenStax, University Physics 3, CC BY-NC-SA 4.0.](pictures/openstax_penetrate.png){width=72%}

Keep the time short, the distance long and the shield thick. Never eat or drink in the laboratory: alpha emitters are harmless outside the body and dangerous inside. Wear your dosimeter and check your hands when you leave.

## Counting statistics

![Left: to get an error ten times smaller you need a hundred times more counts. Right: with a dead time of 100 ns, a rate of one million per second is counted 9 % too low.](figures/counting_en.png)

$$\sigma_N = \sqrt N \qquad\qquad n = \frac{n_\mathrm{seen}}{1 - n_\mathrm{seen}\,\tau}$$

## At the bench: the MCP kills itself if you let it

1. Below $10^{-6}$ mbar only. Pump at least some hours after it was in air.
2. New or vented plates: raise the voltage slowly, over hours, 100 V at a time.
3. Never bright light with voltage on; an ion gauge nearby also makes counts.
4. Count without beam. More than a few counts per second and cm² means dirt, sparks or too much voltage.
5. EPICS must switch the MCP off when the pressure rises. Test it with the real gauge.

## When it goes wrong

| Sign | Cause |
|---|---|
| No counts | voltage, cable, discriminator threshold: look at the pulse with an oscilloscope first |
| Far too many counts | threshold in the noise, light, pressure |
| Counts at regular distance after the main peak | echo in a cable (next chapter) |

## Try it

1. A cup shows 3.2 pA of singly charged ions. How many per second?
2. You count 400. What is the statistical error in percent?

# Signals and timing

## From the ion to the number

![The signal chain, and the pulse at each point.](figures/chain_en.png)

## Cables are not just wires

A pulse of 1 ns is only 20 cm long in a cable. It behaves like a wave. If it finds another resistance at the end, a part comes back.

![A coaxial cable: the outer conductor protects the inner one. Its size ratio sets the 50 Ω. Picture: OpenStax, University Physics 2, CC BY-NC-SA 4.0.](pictures/openstax_coax.png){width=55%}

![The same pulse in a 10-metre cable with and without 50 Ω at the end. The echo looks like a second ion.](figures/cable_en.png){width=80%}

**Rule: 50 Ω cable, 50 Ω at the last device.** An oscilloscope set to 1 MΩ is an open end.

![A square wave on an oscilloscope. The needles at each step are a sign of a badly matched line or probe. Picture: OpenStax, University Physics 2, CC BY-NC-SA 4.0.](pictures/openstax_scope.png){width=38%}

## The cycle: who does what when

One box is the master clock. It opens the RFQ, switches the trap electrodes and starts the TDC. EPICS sets the numbers in this box, but **the network is far too slow and uneven to make the pulses itself**: a network message takes about a millisecond, sometimes 100.

![A typical cycle. The numbers are examples.](figures/cycle_en.png)

| Job | Made by | Exact to |
|---|---|---|
| set a voltage, open a valve | EPICS over the network | 0.1 s |
| step a scan | EPICS, waits for the answer | 10 ms |
| switch electrodes, open the RFQ | pulse generator or FPGA | 1–10 ns |
| measure the arrival | TDC | 0.01–1 ns |

A **TDC** (time-to-digital converter) is a stopwatch with many stops. Check its data sheet for: step size, dead time per channel, stops per start and the longest time it can measure. For MR-TOF you need at least 20 ms.

## At the bench

- Draw the cycle on paper before you program it. Give each pulse a name, the same as in EPICS.
- Trigger the oscilloscope on the master start. Look at every output once, at the **device** end of the cable.
- Give the TDC and the pulse generator the same 10 MHz clock. Else they run apart: 1 ppm over 10 ms is already 10 ns.

## Try it

1. A peak appears 60 ns after each real peak. How long is the badly ended cable?
2. Can EPICS switch an electrode 5 µs after another one?

# Electronics, noise and measuring

## Analog to digital

![Left: a converter has steps. Right: reading too rarely shows slow movements that do not exist.](figures/digital_en.png)

A WAGO module with 0–10 V sends 0 to 32 767. One step is 0.3 mV. If the 10 V stand for 5000 V, one step is 0.15 V, or 31 ppm. For a mirror electrode this is too coarse; for a steerer it is plenty.

**Precise or exact?** *Resolution* is the smallest step. *Accuracy* is how true the value is. *Stability* is how it holds overnight. For an MR-TOF only the stability counts; for a gauge the accuracy; hardly ever the number of digits on the display.

## Noise and ground loops

![A ground loop and its cure.](figures/loop_en.png)

How to hunt 50 Hz, in this order:

1. Short the input at the far end of the cable. Noise gone? Then it comes from the source. Still there? From the cable or the input.
2. Switch off one device after the other: turbo pump, vacuum controller, lamp, phone charger.
3. All devices of one measurement on one socket strip, one ground point.
4. Twisted pairs for DC signals, coax for pulses, and a distance of 20 cm to motor cables.

![Why the safety earth matters: if a wire touches the case, the current runs to ground and the breaker switches off. The colours here are American. In Europe: brown live, blue neutral, green-yellow earth. Picture: OpenStax, University Physics 2, CC BY-NC-SA 4.0.](pictures/openstax_plug.png){width=58%}

## Filters and patience

![A resistor and a capacitor smooth a signal but slow it down. After one time constant RC the output has reached 63 %, after five more than 99 %. Picture: OpenStax, University Physics 2, CC BY-NC-SA 4.0.](pictures/openstax_rc.png){width=72%}

Averaging $n$ readings makes random noise smaller by $\sqrt n$. It does nothing against a drift.

## Control loops

![Temperature of a small box, calculated. P alone stops at 28.9 °C instead of 30 °C. P and I together arrive. Too much gain makes the loop swing for ever.](figures/pid_en.png){width=85%}

$$u = K_p\,e + K_i\int e\,\mathrm dt + K_d\,\frac{\mathrm de}{\mathrm dt}$$

- $P$: the further away, the harder it pushes. It always leaves a rest error.
- $I$: adds up the rest error until it is gone.
- $D$: brakes. Leave it at zero until you really need it.

To tune: $K_i = K_d = 0$. Raise $K_p$ until the loop starts to swing, go back to half. Then raise $K_i$ slowly.

**Two faults that destroy hardware**: the *sign* is wrong, so the heater heats when it is too hot; or the program goes on with the last value (or the setpoint!) when the **sensor fails**. A loop must stop when it has no fresh reading.

## Small computers

![Arduino Uno R4 WiFi. Good for one simple, steady job: read a sensor, move a motor. Picture: Arduino documentation, CC BY-SA 4.0.](pictures/arduino_unor4.png){width=48%}

![Raspberry Pi 4. A full Linux computer: it can run an EPICS server or a camera. Its pins stand only 3.3 V: a 5 V signal breaks them. Picture: Raspberry Pi documentation, CC BY-SA 4.0.](pictures/raspberry_4b.jpg){width=55%}

![A stepper motor with a driver chip and its own supply. The motor current never comes from the Arduino. Picture: Arduino documentation, CC BY-SA 4.0.](pictures/arduino_stepper.png){width=52%}

| | Arduino | Raspberry Pi | WAGO |
|---|---|---|---|
| Pin voltage | 5 V (R4), 3.3 V on some | 3.3 V | 24 V and 0–10 V industrial |
| Runs | one program | Linux | fieldbus or PLC program |
| After a power cut | starts at once | half a minute; the card can break | starts at once |
| Good for | motors, triggers, small sensors | cameras, gateways, screens | everything that must work for ten years |

## Try it

1. A 12-bit converter for 0–5 V: how big is one step?
2. Noise is 1 mV. You want 0.1 mV. How many readings must you average?

# Control: one language for all devices

## The idea

Your laboratory has a hundred devices with ten different languages. EPICS puts a translator, the **IOC**, in front of each. After that, every value has a name, such as `MRTOF:HV:Mirror1:VMon`, and every program on the network can read it in the same way.

![EPICS in its simplest form: servers (IOC) and operator stations (CWS) on one network. Picture: EPICS documentation, EPICS Open License.](pictures/epics_system.png){width=50%}

![Inside an IOC: records in a database, scanned in time, connected to the hardware below and the network above. Picture: EPICS documentation, EPICS Open License.](pictures/epics_ioc.png){width=62%}

![Three records linked in a chain: an input, a calculation, an output. This is how most logic in EPICS is made. Picture: EPICS documentation, EPICS Open License.](pictures/epics_records.png){width=85%}

A record has a value **and** a state: is it fresh, is it within limits? Never use the value without the state. Many faults in laboratory software come from this one point.

## Tools of the community

![Phoebus Data Browser: the history of two values. Picture: Phoebus documentation, Eclipse Public License 1.0.](pictures/phoebus_databrowser.png){width=80%}

![Phoebus: tables of values, their tree, and log settings. Picture: Phoebus documentation, Eclipse Public License 1.0.](pictures/phoebus_example.png){width=80%}

Your own system has these functions in one program (EPICS manual). Phoebus can connect to the same values at any time.

## Three levels of protection

| Level | Made of | Protects | May it fail? |
|---|---|---|---|
| 1 | door switches, relays, emergency stop | **people** | no |
| 2 | interlock in the device or PLC | equipment | rarely |
| 3 | EPICS interlock, alarm, message | the experiment | yes: network, PC, person |

Never move a job from a higher level to a lower one.

## Next

Take the EPICS manual. Chapter 2 runs a complete simulated beamline on your PC in ten minutes, without any device.

# Your first four weeks {#weeks}

A plan for a new student. Each day ends with something you can show.

| Week | Do | Show |
|---|---|---|
| 1. Look | Walk the beamline with the plan. Name each pump, gauge, valve and detector. Read chapters 1 to 6. Safety training. | your own drawing of the line with ten pressures |
| 2. Vacuum | Vent and pump a small test chamber. Record the pump-down with EPICS. Find a leak that somebody made for you. | your curve next to the one in chapter 6 |
| 3. Signals | Pulse generator, cable, oscilloscope: see the echo, cure it. Then an MCP pulse. Count for one minute, ten times. | table: is the spread really $\sqrt N$? |
| 4. Beam | With a colleague: tune an offline source to the first cup, then to the second. Take a spectrum with reference ions. | a saved snapshot and a mass calibration |

## Daily check, five minutes

1. Pressures against yesterday: any point worse by more than a factor of two?
2. Turbo pumps: speed, current, temperature.
3. Cooling water, compressed air, liquid nitrogen and helium levels.
4. Alarms of the night: read them all, write one line in the logbook.
5. High voltage: setpoint and readback the same?

## Ten rules from the bench

1. Change one thing at a time.
2. Write it down before you change it.
3. If it worked yesterday, ask what changed since then.
4. Believe the simple cause first: power, cable, valve, switch.
5. Look at the signal before you look at the software.
6. A reading that never moves is broken.
7. Label both ends of each cable.
8. Take a photo before you take something apart.
9. Save the settings when it works, not when it fails.
10. Leave the bench so that the night shift can work.

# Answers to the exercises {#answers}

| Chapter | Answers |
|---|---|
| 2 | (1) $2^{-200/50} = 1/16 = 6\ \%$. (2) $1/(133\times931\,494) = 8\times10^{-9}$. |
| 3 | (1) Area: $1.2^2 = 1.44$ times. (2) One water molecule (18 u) is attached. |
| 4 | (1) $0.5\sqrt{1.36} = 0.5831$ T. (2) Half the time of $A = 100$: 21 µs. |
| 5 | (1) All scale with the energy: two thirds of the old values. (2) It focuses in one direction and spreads in the other; a second, turned one is needed. |
| 6 | (1) $10^{-2}\times0.5/500 = 10^{-5}$ mbar. (2) $10^{1.667\times3.2-11.33} = 1.0\times10^{-6}$ mbar. |
| 7 | (1) $\tfrac12CU^2 = 1.25$ J. (2) 2 ppm of 93.1 GeV = 186 keV. |
| 8 | (1) $0.147\times133/200 = 0.098$. (2) Four times. |
| 9 | (1) Twice the value: 2.15 MHz. (2) The difference is 0.577 Hz, so 0.25/0.577 = 0.43 s. |
| 10 | (1) $15\ \text{ms}/(2\times60\ \text{ns}) = 125\,000$. (2) $\tfrac12\times5/93\,149\times10\ \text{ms} = 268$ ns. |
| 11 | (1) 20 million. (2) 5 %. |
| 12 | (1) 60 ns / (2 × 5 ns/m) = 6 m. (2) No. A pulse generator does it; EPICS sets the 5 µs in the generator. |
| 13 | (1) 5 V/4095 = 1.2 mV. (2) 100. |

# Words, sources and picture credits {#credits}

## Words

| Word | Meaning |
|---|---|
| AME | Atomic Mass Evaluation: the table of all known masses |
| bunch | a short group of ions that travel together |
| conditioning | raising high voltage slowly so that small sparks clean the surfaces |
| emittance | size times angle spread of a beam |
| FWHM | full width of a peak at half its height |
| getter | material that binds gas chemically |
| interlock | a condition that blocks or stops something |
| isobar | nucleus with the same mass number |
| IOC | the EPICS server program for a group of devices |
| MCP | micro-channel plate detector |
| PV | process variable: one named value in EPICS |
| RFQ | radio-frequency quadrupole: four rods that guide and cool ions |
| SPIG | sextupole ion guide: six RF rods behind the gas cell |
| TDC | time-to-digital converter: an electronic stopwatch |

## Books and papers to read next

- L. S. Brown and G. Gabrielse, *Geonium theory: Physics of a single electron or ion in a Penning trap*, Rev. Mod. Phys. 58, 233 (1986). The theory of chapter 9.
- M. König, G. Bollen, H.-J. Kluge, T. Otto and J. Szerypo, Int. J. Mass Spectrom. Ion Process. 142, 95 (1995). The shape of the TOF-ICR line.
- S. Eliseev et al., Phys. Rev. Lett. 110, 082501 (2013). The first PI-ICR paper.
- M. Wang, W. J. Huang, F. G. Kondev, G. Audi and S. Naimi, *The AME 2020 atomic mass evaluation (II)*, Chin. Phys. C 45, 030003 (2021). The masses used here. [Table at the AMDC, IAEA](https://www-nds.iaea.org/amdc/)
- W. C. Wiley and I. H. McLaren, Rev. Sci. Instrum. 26, 1150 (1955). Time focusing.
- OpenStax, [*University Physics*, volumes 1 to 3](https://openstax.org/details/books/university-physics-volume-1). Free textbook for the physics behind all chapters.
- [EPICS documentation](https://docs.epics-controls.org/) and [Phoebus documentation](https://control-system-studio.readthedocs.io/).

## Picture credits and licences {#licences}

| Pictures | Source | Licence |
|---|---|---|
| marked OpenStax | *University Physics* 1–3, OpenStax, Rice University; files from [github.com/openstax](https://github.com/openstax) | [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) |
| marked Arduino | [Arduino documentation](https://github.com/arduino/docs-content) | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| marked Raspberry Pi | [Raspberry Pi documentation](https://github.com/raspberrypi/documentation) | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| marked EPICS | [EPICS documentation](https://github.com/epics-docs/epics-docs) | EPICS Open License |
| marked Phoebus | [Phoebus](https://github.com/ControlSystemStudio/phoebus) | Eclipse Public License 1.0 |
| marked "your own" | SIMION results of Zhuang Ge | the author's |
| all others | drawn and calculated for this book | yours |

The pictures were only made smaller or put on a white background. **Because of the OpenStax licence this book may be shared freely with these credits, but not sold**, and changed versions must keep the same licence. If you want to sell or print it with a publisher, replace the pictures marked OpenStax.
