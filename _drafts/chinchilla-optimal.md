---
layout: post
title: What's the big deal with LLaMa and Alpaca?
excerpt: In which I learn by writing.
comments: true
tags: computers
---

<img src="/assets/emperor_new_groove.jpeg" />


Have you noticed that no one talks about muppets any more? We've moved onto [camelids](https://en.wikipedia.org/wiki/Camelidae). What's the deal?

Before we get into this, let's take a step back. Now that everything is LLMs built on transformers, there are a few twiddly tweaks you can make in training, but the levers that really matter are: size and quality of pre-training data, number of parameters in the model, and FLOPS in training (floating point operations).

In this brave new world, the community's MO has been Just Trying Things. Amazingly, this has worked very well (which I guess speaks to how wide open the field is right now), although there are very often follow-up works that do the same thing, just better, and often without proper justification. The classic case in my mind are BERT -> RoBERTa and Multilingual BERT -> XLM.

# Chinchilla
[Hoffman et al 2022](https://arxiv.org/pdf/2203.15556.pdf) from DeepMind wrote the infamous the Chinchilla paper, in which they examined the relationship between the 3 levers described above. 

Where idd Chinchilla come from? Apparently it's a riff on Gopher, a prior model.

They actually trained a model, called Chinchilla, but it's more the concept that people pay attention to.

The motivation of this paper is that when researchers create a new LLM, very often the limiting factor is the compute budget. This can be known a priori. From there, we want to know what size model to create, and how much text to train on. 

The big takeaway is that prior models are very often undertrained. Chincilla is orders o

# LLaMa
Meta released LLaMa, with 

# Alpaca

Stanford released Alpaca.