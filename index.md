---
layout: single
author_profile: true
title: "James (Jamie) Rowe"
---

I am a Research Software Engineer helping maintain and develop [MDAnalysis](https://www.mdanalysis.org/). My expertise lies in the areas of molecular simulation, computational chemistry and biophysics. I am based at Kings College London in [Micaela Matta's research group](https://www.mattaresearch.com/).

My PhD research focused on using molecular dynamics simulations to understand how the molecular structure of collagen gives rise to its mechanical behaviour, from how chemical bonds rupture under tensile stress to how water drives collagen contraction.

In 2025 I took part in Google Summer of Code with MDAnalysis and WESTPA, building on-the-fly analysis of weighted ensemble simulations using trajectory streaming.

## Research interests

- Molecular dynamics and enhanced sampling
- Mechanics of biological materials, especially collagen
- Weighted ensemble simulations and scientific software

## Selected publications

{% include publication-list.html selected=true %}

[All publications →](/publications/)

## Recent posts

<ul class="recent-posts">
{% for post in site.posts limit:3 %}
  <li><a href="{{ post.url | relative_url }}">{{ post.title }}</a> <span class="recent-date">{{ post.date | date: "%-d %b %Y" }}</span></li>
{% endfor %}
</ul>

[All posts →](/blog/)
