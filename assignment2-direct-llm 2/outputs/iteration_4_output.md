# ADD 3.0 Iteration 4: Addressing Development and Operations for Hotel Pricing System

---

## Step 1: Review Inputs
The inputs for this iteration include:
- **Quality Attributes**: QA-6 (Modifiability), QA-7 (Deployability), QA-9 (Testability).
- **Architectural Concerns**: CRN-3 (Allocate work to development team), CRN-5 (Set up continuous deployment infrastructure).
- **Constraints**: CON-3 (Code hosted on proprietary Git-based platform), CON-4 (MVP in 2 months).

From these inputs, the architectural drivers for this iteration are:
- Supporting modifiability by enabling protocol extensions without changing core components (QA-6).
- Ensuring deployability across nonproduction environments without code changes (QA-7).
- Enabling full integration testing of all system elements independently of external systems (QA-9).
- Facilitating team collaboration and task allocation (CRN-3).
- Setting up a continuous deployment pipeline (CRN-5).
- Hosting code on the company’s existing Git-based platform (CON-3).

---

## Step 2: Establish the Iteration Goal by Selecting Drivers
**Iteration Goal**: To refine the system architecture to support efficient development and operations practices, including modifiability, testability, deployability, and continuous deployment.

This goal is driven by the need to ensure that the system can be developed, tested, and deployed efficiently while supporting future enhancements and maintaining quality.

---

## Step 3: Choose One or More Elements of the System to Refine
Based on the refined components from previous iterations, we will focus on the following elements:
- **Build and Deployment Pipeline**
- **Testing Infrastructure**
- **Service Configuration Management**
- **API Gateway**
- **Monitoring and Logging**

These elements are critical for ensuring smooth development and operational workflows.

---

## Step 4: Choose One or More Design Concepts That Satisfy the Selected Drivers
To satisfy the selected drivers, the following design concepts are considered:

1. **Infrastructure as Code (IaC)**: Enables consistent and repeatable deployment across environments.
2. **Containerization with Docker**: Supports portable and isolated service deployments.
3. **Continuous Integration/Continuous Deployment (CI/CD) Pipeline**: Automates build, test, and deployment processes.
4. **Mock External Services for Testing**: Allows integration testing without relying on real external systems.
5. **Configuration Separation**: Stores environment-specific settings externally (e.g., via config files or secret management).
6. **Modular API Gateway**: Supports protocol extensions (e.g., gRPC) without modifying core services.

Based on these concepts, the following decisions are made:
- Implement CI/CD using the company's Git-based platform.
- Use Docker containers for each service to enable consistent deployment.
- Set up IaC for cloud resources to ensure reproducibility.
- Introduce mock versions of external services (e.g., User Identity Service, Channel Management System) for testing.
- Store configuration separately from code to support environment-specific settings.
- Design the API Gateway to support multiple protocols without affecting backend services.

---

## Step 5: Instantiate Architectural Elements, Allocate Responsibilities, and Define Interfaces
### Refined Components and Responsibilities
|Component|Responsibility|
|--------|--------------|
|**CI/CD Pipeline**|Automates building, testing, and deploying the system using the company’s Git-based platform.|
|**Docker Containers**|Package each service into isolated, portable units for deployment.|
|**Infrastructure as Code**|Manages cloud resources through declarative templates.|
|**Mock External Services**|Provides simulated behavior for external dependencies during testing.|
|**Configuration Management**|Stores environment-specific settings in external configuration files or secret stores.|
|**API Gateway**|Supports REST and potential future protocols (e.g., gRPC) without modifying backend services.|

### Interfaces
- **Git-based CI/CD Triggers** for automated builds and tests.
- **Docker Image Registry** for storing and deploying container images.
- **External Configuration Files** for environment-specific settings.
- **Mock APIs** for simulating external services during testing.
- **Logging and Monitoring Interface** for integration with observability tools.

---

## Step 6: Sketch Views and Record Design Decisions
### Logical View
```mermaid
graph TD
    A[Developer] --> B[Git Repository]
    B --> C[CI/CD Pipeline]
    C --> D[Docker Build]
    D --> E[Container Registry]
    E --> F[Kubernetes Cluster]
    F --> G[Pricing Service]
    F --> H[Hotel Management Service]
    F --> I[Rate Management Service]
    F --> J[User Management Service]
    F --> K[API Gateway]
    F --> L[Monitoring & Logging]
    M[Test Environment] --> N[Mock External Services]
    N --> O[Test Execution]
```

### Design Decisions
|Decision|Reason|
|--------|------|
|Implement CI/CD Pipeline|Enables fast and reliable delivery of features and fixes (CRN-5).|
|Use Docker Containers|Ensures consistent deployment across environments (QA-7).|
|Apply Infrastructure as Code|Supports reproducible and scalable cloud deployments (CON-6).|
|Introduce Mock External Services|Allows full integration testing without external dependencies (QA-9).|
|Separate Configuration from Code|Facilitates environment-specific settings and avoids technical debt (CRN-4).|
|Design Modular API Gateway|Supports protocol extensibility without modifying core services (QA-6).|

---

## Step 7: Perform Analysis of Current Design and Review Iteration Goal and Achievement of Design Purpose
The current design successfully addresses the development and operations concerns. The use of CI/CD, containerization, IaC, and modular design ensures that the system is easy to develop, test, and deploy. It also supports future modifications and maintains alignment with organizational constraints and timelines.

### Next Steps
- Finalize the architecture based on the four iterations.
- Begin implementation aligned with the defined structure and quality attribute solutions.

--- 

End of Iteration 4 Report