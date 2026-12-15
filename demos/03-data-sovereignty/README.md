# Demo 03 — Your Evidence. Your Infrastructure. Your Control.

**Edition:** Soldado Open Core
**Version tested:** 0.5.0a1
**Status:** Initial proof of concept
**Test date:** 15 December 2026

## 1. Objective

Demonstrate how an enterprise can collect, validate
and analyze AI security evidence on infrastructure
it controls, without relying on an external
evidence-processing service.

This demonstration uses a fictional financial
services organization, Kestrel Financial, with
real cloud infrastructure and test identities.

## 2. Business Questions

- Who has been granted access to enterprise AI?
- Who has actually used the AI application?
- Can observed activity be attributed to an
  authenticated enterprise identity?
- Can evidence be processed locally?
- Can graph relationships be traced to their
  supporting evidence?

## 3. Reference Architecture

```mermaid
flowchart TD
    A[Employee] --> B[Microsoft Entra ID]
    B --> C[Azure App Service]
    C --> D[Microsoft Foundry]
    D --> E[Phi-4-mini-instruct]
    C --> F[Metadata-only JSONL evidence]
    F --> G[Local evidence storage]
    G --> H[Soldado Open Core]
    H --> I[Evidence graph]
    H --> J[Local HTML viewer]
    B -. Planned native exports .-> G
    D -. Planned usage evidence .-> G
```

## 4. Technology Stack

| Component | Technology |
|---|---|
| Identity provider | Microsoft Entra ID |
| Application hosting | Azure App Service F1 |
| Backend | Python 3.12 and Flask |
| Web server | Gunicorn |
| Frontend | HTML, CSS and JavaScript |
| AI platform | Microsoft Foundry |
| Model | Phi-4-mini-instruct |
| Evidence format | JSONL |
| Evidence engine | Soldado Open Core 0.5.0a1 |

## 5. Testing Methodology

### Test 01 — Application Unit Testing

Execute the Python unit tests to validate application
health, frontend rendering, request validation,
mocked inference and error handling.

### Test 02 — Enterprise Authentication

Authenticate a fictional employee through
Microsoft Entra ID and access the cloud-hosted
Kestrel AI Assistant.

### Test 03 — Cloud AI Inference

Submit a test question through the authenticated
chatbot and verify that Microsoft Foundry returns
an AI-generated response.

### Test 04 — Evidence Collection

Capture interaction metadata following a successful
AI request and export the JSONL evidence file
from Azure App Service.

The application records:

- Unique event identifier
- UTC timestamp
- Authenticated actor identifier
- Session identifier
- AI application
- Model deployment
- AI provider
- Successful inference outcome

Each successful request represents one demonstration
session under the current implementation.

Raw prompts, responses, API keys and access tokens
are not included in this custom evidence record.

### Test 05 — Identity Correlation

Independently query Microsoft Entra ID using the
recorded actor identifier.

Verify that the identifier corresponds to the
employee who performed the AI interaction.

### Test 06 — Soldado Evidence Processing

Process the collected JSONL evidence using the
public Soldado Open Core package.

Generate the evidence graph and inspect the
observed relationship using the local HTML viewer.

## 6. Actual Test Results

| Test | Result | Observation |
|---|---|---|
| Application unit tests | PASS | 6 of 6 passed |
| Enterprise authentication | PASS | Employee successfully authenticated |
| Cloud AI inference | PASS | AI response received |
| Metadata collection | PASS | Real interaction evidence captured |
| Evidence export | PASS | JSONL file downloaded from Azure |
| Identity correlation | PASS | Actor matched to Entra employee |
| Soldado graph generation | PASS | Graph successfully generated |
| Observed usage relationship | PASS | Identity-to-agent uses edge displayed |
| Configuration isolation | PARTIAL | Unrelated sample configuration nodes present |
| Access assignment ingestion | PENDING | Native Entra exports not yet integrated |
| Foundry usage integration | PENDING | Native metrics not yet integrated |
| Offline processing | PENDING | Network isolation test not yet performed |
| Unauthorized access test | PENDING | Negative authorization test deferred |

## 7. Evidence Processing Results

| Metric | Observed value |
|---|---:|
| Real interaction records collected | 1 |
| Evidence file size | 406 bytes |
| Verified employee identities in activity evidence | 1 |
| Observed AI applications | 1 |
| Observed successful AI interactions | 1 |
| Automated application tests passed | 6 |
| Soldado plug-ins installed | 0 |

The interaction was generated through an actual
Azure-hosted AI application using a fictional
employee account.

This is real operational test evidence, not a
manually fabricated interaction record.

## 8. Observed Activity Relationship

```mermaid
flowchart LR
    A[Alice Morgan - Test Employee] -->|uses| B[Kestrel AI Assistant]
```

The original graph displayed the employee's
identity identifier. An independent Entra query
confirmed that it belonged to Alice Morgan.

This illustration simplifies the verified
activity relationship. It is not the original
Soldado graph export.

## 9. Security and Data Handling

- Employee authentication uses Microsoft Entra ID.
- AI interaction evidence contains metadata only.
- Credentials are supplied through environment
  variables and excluded from version control.
- Real evidence and generated graphs are private.
- No employee passwords are stored in source code.
- No native Foundry adapter is assumed.
- The demonstration uses Soldado Open Core only.

The data sovereignty objective applies to Soldado
evidence processing, not the geographic processing
guarantees of upstream cloud AI inference.

## 10. Current Limitations

- Only one real interaction record has been tested.
- The existing application tests do not independently
  establish complete telemetry test coverage.
- The initial graph includes unrelated authority
  relationships from Soldado's sample configuration.
- Employee-level authority versus activity analysis
  requires additional Entra evidence.
- Absence of recorded activity is not proof that
  an employee has never used AI.
- Graph provenance requires further validation.
- Offline processing has not yet been demonstrated.
- No automated risk assessment is claimed.

## 11. Reproducing the Local Evidence Test

Install the pinned Soldado Open Core package:

```bash
python -m pip install soldado==0.5.0a1
```

Validate an exported interaction evidence file:

```bash
soldado validate evidence_private/azure/kestrel-interactions.jsonl
```

Build the graph using a reviewed demonstration
configuration:

```bash
soldado build \
  evidence_private/azure/kestrel-interactions.jsonl \
  --config /path/to/reviewed/config \
  --out outputs/azure-demo/
```

Generate the HTML viewer:

```bash
soldado view outputs/azure-demo/
```

The original proof of concept used Soldado's
sample configuration. A clean, dedicated Azure
configuration is still to be prepared.

## 12. Roadmap

- Generate additional authenticated employee activity.
- Collect native Microsoft Entra evidence.
- Collect Microsoft Foundry usage evidence.
- Develop a clean demonstration configuration.
- Compare granted access with observed AI activity.
- Validate relationship provenance.
- Demonstrate network-isolated evidence processing.
- Implement agent-driven test automation.
- Implement Managed Identity authentication.
- Introduce GitHub Actions CI/CD.

## 13. Conclusion

The initial proof of concept demonstrates that
real enterprise AI activity can be captured as
structured metadata, correlated with an enterprise
identity and processed using Soldado Open Core.

Further evidence integration and offline validation
are required to complete the full data sovereignty
demonstration.

