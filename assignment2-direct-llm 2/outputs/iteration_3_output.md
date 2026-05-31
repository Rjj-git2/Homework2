# ADD 3.0 Iteration 3: Addressing Reliability and Availability Quality Attributes for Hotel Pricing System

---

## Step 1: Review Inputs
The inputs for this iteration include:
- **Quality Attributes**: QA-2 (Reliability), QA-3 (Availability), QA-8 (Monitorability).
- **Architectural Concerns**: CRN-4 (Avoid technical debt), CRN-5 (Set up continuous deployment).
- **Constraints**: CON-6 (Cloud-native approach).

From these inputs, the architectural drivers for this iteration are:
- Ensuring 100% successful price change publication and delivery to the Channel Management System (QA-2).
- Achieving 99.9% uptime for pricing queries outside of maintenance windows (QA-3).
- Enabling performance and reliability monitoring (QA-8).
- Supporting cloud-native deployment with high availability and fault tolerance (CON-6).

---

## Step 2: Establish the Iteration Goal by Selecting Drivers
**Iteration Goal**: To refine the system architecture to ensure reliable and highly available operation, particularly for price change processing and query handling.

This goal is driven by the need to meet strict SLAs for reliability and availability while supporting robust monitoring and recovery mechanisms.

---

## Step 3: Choose One or More Elements of the System to Refine
Based on the refined components from previous iterations, we will focus on the following elements:
- **Pricing Service**
- **Kafka Messaging**
- **Channel Management System Integration**
- **API Gateway**
- **Monitoring Infrastructure**

These elements are critical for ensuring reliability and availability in the system.

---

## Step 4: Choose One or More Design Concepts That Satisfy the Selected Drivers
To satisfy the selected drivers, the following design concepts are considered:

1. **Redundancy and Failover Mechanisms**: Ensure that no single point of failure exists in the system.
2. **Message Persistence and Retries**: Use Kafka's durability features to guarantee message delivery.
3. **Circuit Breaker Pattern**: Prevent cascading failures during service outages.
4. **Health Checks and Auto-Scaling**: Enable self-healing and dynamic resource allocation in the cloud.
5. **Centralized Monitoring and Logging**: Collect metrics and logs for real-time monitoring and troubleshooting.

Based on these concepts, the following decisions are made:
- Implement redundancy and failover for all core services.
- Use Kafka’s persistent message queues with retry logic for price change events.
- Introduce circuit breakers in the API Gateway and inter-service communication.
- Add health checks and auto-scaling for cloud-native deployment.
- Set up centralized logging and monitoring using cloud-native tools.

---

## Step 5: Instantiate Architectural Elements, Allocate Responsibilities, and Define Interfaces
### Refined Components and Responsibilities
|Component|Responsibility|
|--------|--------------|
|**Pricing Service**|Ensures reliable price change processing with retries and idempotency.|
|**Kafka Messaging**|Guarantees message persistence and delivery through durable topics and consumer groups.|
|**Channel Management System Integration**|Supports retry logic and status tracking for published price changes.|
|**API Gateway**|Implements circuit breakers and rate limiting to prevent cascading failures.|
|**Monitoring Infrastructure**|Collects logs, metrics, and traces for real-time monitoring and alerting.|

### Interfaces
- **Health Check Endpoints** for each service.
- **Retry Logic** for failed price change operations.
- **Monitoring APIs** for collecting metrics and logs.
- **Alerting Interface** for triggering notifications based on thresholds.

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
    G --> H[Channel Management System]
    C --> I[Pricing DB]
    D --> J[Hotel DB]
    E --> K[Rate DB]
    F --> L[User DB]
    M[Monitoring Infrastructure] --> N[Logs]
    M --> O[Metric Collection]
    M --> P[Alerting]
```

### Design Decisions
|Decision|Reason|
|--------|------|
|Implement Redundancy and Failover|Eliminates single points of failure and ensures high availability (QA-3).|
|Use Kafka for Persistent Message Delivery|Guarantees message delivery and supports retries (QA-2).|
|Add Circuit Breakers in API Gateway|Prevents cascading failures during service outages (QA-2).|
|Integrate Health Checks and Auto-Scaling|Supports cloud-native resilience and scalability (CON-6).|
|Set Up Centralized Monitoring|Enables real-time visibility into system performance and reliability (QA-8).|

---

## Step 7: Perform Analysis of Current Design and Review Iteration Goal and Achievement of Design Purpose
The current design successfully addresses the reliability and availability quality attributes. The use of redundant services, persistent messaging, circuit breakers, and centralized monitoring ensures that the system can operate reliably under load and recover quickly from failures.

### Next Steps
- Proceed to **Iteration 4** to address development and operations concerns such as modifiability, deployability, and testability.
- Continue refining the architecture to support future protocol extensions and maintainability.

--- 

End of Iteration 3 Report