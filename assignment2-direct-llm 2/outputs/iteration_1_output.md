# ADD 3.0 Iteration 1: Establishing an Overall System Structure for Hotel Pricing System

## Step 1: Review Inputs
The inputs for this iteration include:
- **Design Purpose**: Greenfield development to replace the existing system.
- **Primary Functionality**: Use cases HPS-1 through HPS-6.
- **Quality Attributes**: QA-1 through QA-9, with a focus on performance, reliability, availability, scalability, and security.
- **Architectural Concerns**: CRN-1 (Establish overall initial system structure), CRN-2 (Leverage Java, Angular, Kafka), CRN-4 (Avoid technical debt), CRN-5 (Set up continuous deployment).
- **Constraints**: CON-1 (Web browser access across platforms), CON-2 (Cloud identity and hosting), CON-3 (Proprietary Git platform), CON-4 (MVP in 2 months), CON-5 (REST APIs initially), CON-6 (Cloud-native approach).

From these inputs, the architectural drivers for this iteration are:
- Establishing an overall system structure (CRN-1).
- Leveraging team knowledge of Java, Angular, and Kafka (CRN-2).
- Supporting cloud-native design (CON-6).
- Enabling web-based access across platforms (CON-1).
- Avoiding technical debt (CRN-4).

---

## Step 2: Establish the Iteration Goal by Selecting Drivers
**Iteration Goal**: To establish the high-level system architecture that supports cloud-native deployment, leverages known technologies (Java, Angular, Kafka), and enables cross-platform web access.

This goal is driven by the need to create a scalable, maintainable, and deployable system from scratch while aligning with the team's expertise and organizational constraints.

---

## Step 3: Choose One or More Elements of the System to Refine
Since this is a greenfield project, we start with the entire system as the only element to refine. The system will be decomposed into logical components based on functional and non-functional requirements.

---

## Step 4: Choose One or More Design Concepts That Satisfy the Selected Drivers
To satisfy the selected drivers, the following design concepts are considered:

1. **Microservices Architecture**: Enables modularity, scalability, and independent deployment—critical for cloud-native systems.
2. **Frontend-Backend Separation**: Supports cross-platform web access and allows frontend (Angular) and backend (Java) to evolve independently.
3. **Event-Driven Communication**: Using Kafka for asynchronous communication between services ensures decoupling and supports real-time updates.
4. **Cloud-Native Deployment**: Leverages containerization (e.g., Docker) and orchestration (e.g., Kubernetes) for scalability and portability.
5. **API Gateway**: Centralizes API management, authentication, and routing, supporting REST and future protocol extensions.

Based on these concepts, the following decisions are made:
- Adopt a microservices architecture.
- Use Angular for the frontend and Java (Spring Boot) for the backend.
- Implement event-driven communication using Kafka.
- Deploy the system in a cloud-native environment using containers and orchestration tools.
- Introduce an API gateway to manage external interactions.

---

## Step 5: Instantiate Architectural Elements, Allocate Responsibilities, and Define Interfaces
### High-Level Components
1. **User Interface (UI)**: Built with Angular, provides a web-based interface for users to interact with the system.
2. **API Gateway**: Manages incoming requests, routes them to appropriate services, and handles authentication via the User Identity Service.
3. **Pricing Service**: Handles price changes, calculations, and publishing to the Channel Management System.
4. **Hotel Management Service**: Manages hotel data, including tax rates, room types, and available rates.
5. **Rate Management Service**: Manages rate definitions and business rules.
6. **User Management Service**: Manages user permissions and roles.
7. **Kafka Messaging**: Used for asynchronous communication between services.
8. **Channel Management System Integration**: Exposes a REST API to push updated pricing information.
9. **Database Layer**: Stores hotel, rate, and user data.

### Interfaces
- **REST APIs** for service-to-service communication and external queries.
- **Kafka Topics** for event-based communication (e.g., price change events).
- **Authentication Interface** with the User Identity Service.

---

## Step 6: Sketch Views and Record Design Decisions
### Logical View
```mermaid
graph TD
    A[User Interface] --> B[API Gateway]
    B --> C[Pricing Service]
    B --> D[Hotel Management Service]
    B --> E[Rate Management Service]
    B --> F[User Management Service]
    C --> G[Kafka]
    D --> G
    E --> G
    G --> H[Channel Management System]
    C --> I[Database]
    D --> I
    E --> I
    F --> I
```

### Design Decisions
|Decision|Reason|
|--------|------|
|Adopt Microservices Architecture|Supports scalability, modularity, and independent deployment.|
|Use Angular for Frontend|Enables cross-platform web access and leverages team expertise.|
|Use Java (Spring Boot) for Backend|Aligns with team knowledge and supports robust enterprise features.|
|Implement Event-Driven Communication with Kafka|Ensures decoupling and supports real-time updates.|
|Deploy in Cloud-Native Environment|Meets organizational constraint for cloud deployment and scalability.|
|Introduce API Gateway|Centralizes API management and supports future protocol extensions.|

---

## Step 7: Perform Analysis of Current Design and Review Iteration Goal and Achievement of Design Purpose
The current design satisfies the iteration goal of establishing an overall system structure that supports cloud-native deployment, leverages known technologies, and enables cross-platform web access. The system is modular, scalable, and aligned with the team’s expertise and organizational constraints.

### Next Steps
- Proceed to **Iteration 2** to identify structures that support primary functionality (e.g., use cases HPS-1 through HPS-6).
- Continue refining the architecture to address additional quality attributes such as performance, reliability, and security in subsequent iterations.

--- 

End of Iteration 1 Report