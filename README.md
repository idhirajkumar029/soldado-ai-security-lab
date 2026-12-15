# Soldado AI Security Lab

A community-driven lab for reproducible enterprise AI
security use cases, reference architectures and integrations
showcasing Soldado Open Core and Soldado Pro.

## Objective

Demonstrate enterprise AI access visibility, identity
management, evidence provenance and customer-controlled
security evidence processing.

## Demonstrations

| Demo | Use case | Edition | Status |
|---|---|---|---|
| 01 | AI Access Visibility | TBD | Planned |
| 02 | Authority vs Activity | TBD | Planned |
| 03 | Data Sovereignty | Open Core | In development |

## Current Implementation

- Fictional organization: Kestrel Financial
- Identity provider: Microsoft Entra ID
- AI platform: Microsoft Foundry
- Application: Kestrel AI Assistant
- Backend: Python Flask
- Evidence engine: Soldado Open Core 0.5.0a1

## Repository Structure

- infrastructure/: Cloud and identity configurations
- shared/: Reusable application and evidence components
- demos/: Individual demonstration implementations
- plugins/: Optional Soldado extensions
- sample_data/: Synthetic evidence
- tests/: Automated validation
- docs/: Architecture and implementation guides

## Security

Never commit credentials, authentication tokens,
private identity evidence or confidential application logs.

## License

Pending selection.

## Demonstration Results

- [Demo 03 — Architecture, Testing Methodology and Results](demos/03-data-sovereignty/README.md)
