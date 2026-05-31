# ADD 3.0 Iteration 2: Identifying Structures to Support Primary Functionality for Hotel Pricing System

---

## Step 1: Review Inputs
The inputs for this iteration include:
- **Primary Functionality**: Use cases HPS-1 (Log In), HPS-2 (Change Prices), HPS-3 (Query Prices), HPS-4 (Manage Hotels), HPS-5 (Manage Rates), and HPS-6 (Manage Users).
- **Quality Attributes**: QA-1 through QA-9, with a focus on performance, reliability, availability, scalability, and security.
- **Architectural Concerns**: CRN-2 (Leverage Java, Angular, Kafka), CRN-4 (Avoid technical debt).
- **Constraints**: CON-1 (Web browser access across platforms), CON-2 (Cloud identity and hosting), CON-5 (REST APIs initially).

From these inputs, the architectural drivers for this iteration are:
- Supporting primary functionality (HPS-1 to HPS-6).
- Ensuring secure and efficient user authentication and authorization (HPS-1).
- Enabling price change and simulation capabilities (HPS-2).
- Supporting query operations (HPS-3).
- Managing hotel, rate, and user data (HPS-4, HPS-5, HPS-6).
- Maintaining REST-based API support (CON-5).

---

## Step 2: Establish the Iteration Goal by Selecting Drivers
**Iteration Goal**: To identify and refine system structures that directly support the primary functionality of the Hotel Pricing System, including user authentication, price management, query handling, and administrative functions.

This goal is driven by the need to ensure that all core use cases are supported in the architecture and that the system can be implemented within the MVP timeline (2 months).

---

## Step 3: Choose One or More Elements of the System to Refine
Based on the high-level components established in Iteration 1, we will refine the following elements:
- **Pricing Service**
- **Hotel Management Service**
- **Rate Management Service**
- **User Management Service**
- **API Gateway**

These services are central to supporting the primary functionality of the system.

---

## Step 4: Choose One or More Design Concepts That Satisfy the Selected Drivers
To satisfy the selected drivers, the following design concepts are considered:

1. **Service Decomposition Based on Bounded Contexts**: Each service (e.g., Pricing, Hotel Management) encapsulates its own domain logic and data.
2. **CQRS Pattern for Query and Command Separation**: Supports fast read operations (QA-4) and ensures consistency during write operations (QA-2).
3. **Event Sourcing for Price Changes**: Captures changes as events (via Kafka) to support auditability and replayability.
4. **Role-Based Access Control (RBAC)**: Enforces permissions based on user roles (HPS-1, QA-5).
5. **RESTful API Endpoints**: Aligns with constraint CON-5 and supports external queries (HPS-3).

Based on these concepts, the following decisions are made:
- Apply CQRS pattern in the Pricing Service to separate query and command operations.
- Implement event sourcing using Kafka for tracking price changes.
- Integrate RBAC into the API Gateway and User Management Service.
- Define RESTful endpoints for each service to support internal and external interactions.

---

## Step 5: Instantiate Architectural Elements, Allocate Responsibilities, and Define Interfaces
### Refined Components and Responsibilities
|Component|Responsibility|
|--------|--------------|
|**Pricing Service**|Handles price changes, simulations, and publishing to Channel Management System. Uses CQRS to separate read/write models.|
|**Hotel Management Service**|Manages hotel data such as tax rates, room types, and available rates.|
|**Rate Management Service**|Defines and manages rate calculation rules.|
|**User Management Service**|Manages user roles, permissions, and authentication via cloud identity service.|
|**API Gateway**|Routes requests, enforces authentication/authorization, and provides REST endpoints.|
|**Kafka Messaging**|Used for event sourcing and asynchronous communication between services.|
|**Database Layer**|Each service has its own database for bounded context isolation.|

### Interfaces
- **REST APIs** for external and internal service-to-service communication.
- **Kafka Topics** for event-driven communication (e.g., `price-change-event`, `hotel-update-event`).
- **Authentication Interface** with Cloud Identity Service (CON-2).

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
    C --> I[Pricing DB]
    D --> J[Hotel DB]
    E --> K[Rate DB]
    F --> L[User DB]
```

### Design Decisions
|Decision|Reason|
|--------|------|
|Apply CQRS in Pricing Service|Supports fast query responses (QA-4) and consistent updates (QA-2).|
|Use Event Sourcing with Kafka|Captures price change history and supports auditability (QA-8).|
|Implement RBAC|Enforces role-based access control (QA-5).|
|Decouple Services with REST and Kafka|Supports modularity and scalability (CRN-1, QA-4).|
|Isolate Data per Service|Aligns with bounded contexts and avoids tight coupling (CRN-4).|

---

## Step 7: Perform Analysis of Current Design and Review Iteration Goal and Achievement of Design Purpose
The current design successfully identifies and refines the structures necessary to support the primary functionality of the Hotel Pricing System. The use of CQRS, event sourcing, and RESTful APIs ensures that the system can handle price changes, queries, and administrative tasks efficiently and securely.

### Next Steps
- Proceed to **Iteration 3** to address reliability and availability quality attributes.
- Continue refining the architecture to meet performance and security requirements in subsequent iterations.

--- 

End of Iteration 2 Report