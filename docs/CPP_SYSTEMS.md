# C++ Systems — Project Guide

<div align="center">

<a href="https://isocpp.org/"><img height="48" width="48" alt="C++ logo" src="https://cdn.simpleicons.org/cplusplus" /></a>

**Three C++ systems: two modular management applications and one embedded
sensor-gate controller.**

</div>

This page is the reading guide for the C++ work linked from the
[portfolio README](../README.md). Each repository below is a self-contained
system; this guide explains what each one demonstrates, how they differ, and
where to start reading the code. Build and run instructions live in each
repository's own README, which is the authoritative source for its toolchain.

## The three systems at a glance

| System | Domain | Core ideas demonstrated |
|---|---|---|
| [Supermarket-Management-System-CPP](https://github.com/marbdalftah72-spec/Supermarket-Management-System-CPP) | Point of sale / inventory | OOP with inheritance and polymorphism, data structures, persistent file handling, CSV data, Makefile build |
| [Pharmacy-Management-System-CPP](https://github.com/marbdalftah72-spec/Pharmacy-Management-System-CPP) | Pharmacy operations | Modular design, inventory and expiry tracking, prescription billing, customer records, file I/O, CSV data, Makefile build |
| [Automatic-Sensor-Gate-Embedded-System](https://github.com/marbdalftah72-spec/Automatic-Sensor-Gate-Embedded-System) | Embedded control | Arduino firmware, ultrasonic distance profiling, PIR motion detection, servo motor actuation, sensor interfacing |

## How to read each system

### Supermarket management

Start with the class hierarchy: the design exercises inheritance and
polymorphism across the store's entities, then layers a point-of-sale and
inventory ledger on top with persistent file storage, so state survives
between runs. Good entry points are the headers under `include/` for the
object model and the `data/` folder for the on-disk CSV format.

### Pharmacy management

The modular counterpart to the supermarket system, specialised for a
dispensary: batch-level inventory with expiry tracking (oldest stock is
dispensed first), prescription billing, and customer records. Comparing the
two management systems side by side shows the same OOP and file-I/O patterns
adapted to different domain rules — stock rotation and expiry matter here in
a way they do not at a supermarket till.

### Automatic sensor gate

The embedded member of the set: firmware that reads an ultrasonic sensor for
approach profiling and a PIR sensor for motion detection, then drives a
servo to open and close a gate barrier. It is the hardware-facing complement
to the two desktop systems — the same language applied to real-time sensor
input and motor output instead of records and files.

## What this set shows together

- **Object-oriented design in practice** — inheritance, polymorphism and
  modular decomposition applied to two different business domains.
- **Persistence without a database server** — structured file handling and
  CSV storage that keep application state durable between runs.
- **C++ across the stack** — from command-line management systems built with
  Makefiles to Arduino firmware controlling sensors and a servo.

For the wider project catalog, return to the
[portfolio README](../README.md) or browse
[all repositories](https://github.com/marbdalftah72-spec?tab=repositories).
