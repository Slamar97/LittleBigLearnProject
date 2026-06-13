# Project Goal
The goal of this project is to learn, understand, and document my journey of studying pathfinding algorithms used to find a route between points A and B.

Additionally, if I have enough motivation, I would like to compare performance across different programming languages. The options I am considering are: Python 3, Rust, Go, C#, and C++.

The goal is to find the most efficient language for the tasks described in the specification below, based on two factors:

1. Execution time.
2. RAM consumption.

# Motivation
I want to learn and fully understand something instead of constantly relying on knowledge provided by AI. This does not exclude using AI tools during this journey.

For me, the motivation is to understand something well enough that, when someone asks me about it, I will be able to explain it.

There is also one additional goal described at the end of the project background section.

# Project Background
In the past, I wrote a bot for the game [Transport Tycoon](https://transporttycoon.pl) that performed basic actions for me.

I hope the creators of the game are not reading this.

The game is about managing a transportation company.

I have a colleague at work — hi, Stefan 👋 — who enjoys sharing his programming knowledge and project experience, and encourages people to try new things.

During one of our conversations, he connected the following dots:

- I wanted to create something new.
- He knew about my previous game bot.

He suggested expanding the bot by adding optimal route calculation using the A* algorithm. That is where this idea and project came from.

I am the kind of person who does not enjoy creating things without a practical use case.

For example:

> Create a script that displays `Hello, World!` on the screen.

Who is actually going to use that?

My additional goal is to publish this project on a Git platform such as GitHub or Codeberg, and perhaps also create videos about it for YouTube.

This would give the project another purpose: sharing knowledge.

I have never done that before, but there has to be a first time.

# Project Stages
### 1. Calculating a route on an ASCII grid using `Dijkstra's algorithm`

Initially, movements will either have no cost or all movements will have an equal cost of `1`.

This will be the first step into the topic and will include:

- Mapping ASCII characters to a two-dimensional array.
- Attempting to implement the algorithm.
- Calculating how many possible paths exist.
- Determining which path or paths are optimal.

I will repeat this process using several larger or more complicated examples than the one below:

```text
S . . . #
# # . . #
. . . # .
. # . . E
```
### 2. Repeating the tasks from the first stage, but adding movement weights and costs using the A* algorithm

### 3. Level up: working with OpenStreetMap data in the .osm.pbf format using Dijkstra's algorithm and A*

# Requirements / Specification
All specification requirements, including hardware and software requirements, will be provided later, once the first steps of the project have been completed.