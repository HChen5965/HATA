# HATA Skill Specification Document (SSD)

## Overview

---

# Preface

The **HATA (Human and Entity-centric Agent Travelling-based Ontology) Skill Specification Document (SSD)** defines the technical and functional requirements for reproducing the HATA system for intelligent well re-evaluation. It describes the system architecture, ontology design, multi-agent capabilities, workflow execution, dataset reconstruction mechanisms, governance model, evaluation methodology, deployment requirements, and implementation interfaces.

The HATA framework was originally developed as a research-oriented intelligent system for ontology-driven well re-evaluation and high-quality dataset reconstruction in mature oil and gas fields. Whilst the accompanying research paper presents the conceptual foundation, methodology, and experimental validation, the implementation of the production system contains proprietary engineering components and confidential source code that cannot be publicly released.

For this reason, the source code of the original HATA implementation is **not included** in this publication.

Instead, this Skill Specification Document has been prepared as the authoritative technical specification for system reproduction. Together with the accompanying research paper, this document provides sufficient information for researchers, engineers, and software developers to independently implement a functionally equivalent HATA system whilst preserving the architectural principles, workflow logic, ontology semantics, and agent collaboration mechanisms proposed in the original work.

It should therefore be emphasised that this SSD is **not intended to replace the research paper**, nor does it attempt to disclose proprietary implementation details. Rather, it complements the published paper by translating the conceptual framework into a reproducible engineering specification.

Readers are strongly encouraged to study both the research paper and this Skill Specification Document together when reproducing or extending the HATA framework.

---

# Purpose

The purpose of this Skill Specification Document is to provide a comprehensive and implementation-oriented specification for reproducing the HATA system.

Specifically, this document aims to:

* define the overall architecture of the HATA framework;
* specify the ontology model and semantic knowledge representation;
* standardise the responsibilities and capabilities of each intelligent agent;
* define reproducible workflow execution procedures;
* specify dataset reconstruction through the Model Control Protocol (MCP);
* formalise Human-in-the-Loop governance and decision control;
* establish benchmark and evaluation requirements;
* define deployment, interface, and interoperability specifications;
* provide reproducibility guidance for independent implementations.

This specification serves as the primary engineering reference for implementing HATA in academic research, industrial applications, and future system extensions.

---

# Scope

This document specifies the behaviour of the HATA framework at the system level.

The specification includes:

* system architecture;
* ontology specification;
* multi-agent skill specification;
* workflow execution;
* dataset reconstruction;
* Model Control Protocol integration;
* human-in-the-loop governance;
* evaluation methodology;
* deployment requirements;
* reproducibility requirements;
* interface specifications;
* skill registry.

The following aspects are intentionally outside the scope of this document:

* proprietary source code;
* commercial software components;
* organisation-specific deployment policies;
* confidential engineering datasets;
* hardware implementation details;
* vendor-specific database technologies.

---

# Intended Audience

This document is intended for:

* AI researchers;
* petroleum engineers;
* software engineers;
* ontology engineers;
* knowledge graph developers;
* multi-agent system developers;
* industrial digital transformation teams;
* researchers seeking to reproduce the HATA framework.

Readers are expected to possess a general understanding of ontology engineering, large language models, multi-agent systems, and intelligent oilfield workflows.

---

# Relationship to the Research Paper

The accompanying research paper introduces the theoretical foundation, system motivation, methodology, and experimental validation of the HATA framework.

This Skill Specification Document extends the paper by providing:

* implementation specifications;
* software architecture;
* ontology contracts;
* agent contracts;
* workflow definitions;
* interface specifications;
* reproducibility guidance;
* deployment requirements.

Together, the paper and the SSD provide a complete reference for understanding, implementing, evaluating, and extending the HATA framework.

---

# Document Contents

This Skill Specification Document is organised as follows.

| Chapter        | Description                                    |
| -------------- | ---------------------------------------------- |
| **Chapter 1**  | Introduction                                   |
| **Chapter 2**  | System Overview and Architecture               |
| **Chapter 3**  | Ontology Specification                         |
| **Chapter 4**  | Multi-Agent Skill Specification                |
| **Chapter 5**  | Workflow Specification                         |
| **Chapter 6**  | MCP and Dataset Reconstruction Specification   |
| **Chapter 7**  | Human-in-the-Loop and Governance Specification |
| **Chapter 8**  | Evaluation and Benchmark Specification         |
| **Chapter 9**  | Deployment and Reproducibility Specification   |
| **Appendix A** | Reproducibility Guide                          |
| **Appendix B** | Interface Specification                        |
| **Appendix C** | Skill Registry and Capability Specification    |

---

# Conformance

A software implementation may claim compliance with this Skill Specification Document only if it satisfies all mandatory requirements defined within the normative chapters of this document.

Compliance shall be assessed according to the evaluation criteria, interface contracts, governance requirements, and reproducibility guidelines specified herein.

Appendices provide implementation guidance and reference materials intended to facilitate interoperability and reproducibility but do not supersede the normative requirements defined in the main chapters.

---

# Version Information

**Document Title**

HATA Skill Specification Document (SSD)

**Version**

Version 1.0

**Status**

Public Reproducibility Specification

**Language**

British English

**Companion Document**

*HATA: Human and Entity-centric Agent Travelling-based Ontology for Intelligent Well Re-evaluation* (Research Paper)
