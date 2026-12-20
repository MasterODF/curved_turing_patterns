# Turing patterns on curved surfaces

Simulation of the Schnakenberg reaction-diffusion system on closed curved surfaces, for the Dynamical Systems course of the Master in Physics of Complex Systems at UIB.

The surface is an icosphere obtained by subdividing an icosahedron. The Laplace-Beltrami operator is discretized with the cotangent formula, and the equations are integrated with a semi-implicit scheme (implicit diffusion, explicit reaction). The resulting pattern is identified by projecting it onto spherical harmonics.

## Usage

Everything is in `Simulator.ipynb`. It needs NumPy, SciPy, NetworkX and Matplotlib.

## Work in progress

Validation of the eigenvalues of the discrete operator, patterns on prolate spheroids, and patterns on a slowly growing sphere.
