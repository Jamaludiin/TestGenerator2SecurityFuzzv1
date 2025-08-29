# Mermaid Diagrams for Research Paper Analysis

## 1. Test Generation Pipeline Flow

```mermaid
flowchart TD
    A[Target Programs] --> B[LLMFuzzTestGen Pipeline]
    B --> C[Semantic Analysis]
    C --> D[Input Value Generation]
    D --> E[Category-Specific Test Construction]
    E --> F[Iterative Feedback Loop]
    F --> G[Test Execution]
    G --> H[Success/Failure Analysis]
    H --> I[Feedback Integration]
    I --> F
    
    A1[ATM] --> A
    A2[Calculator] --> A
    A3[Student] --> A
    
    E1[Quick Tests<br/>2 iterations] --> E
    E2[Comprehensive Tests<br/>5 iterations] --> E
    E3[Security Tests<br/>3 iterations] --> E
```

## 2. Program Performance Comparison

```mermaid
graph LR
    subgraph "ATM Performance"
        ATM1[Success Rate: 84.2%]
        ATM2[Test Cases: 19]
        ATM3[Files: 4]
    end
    
    subgraph "Calculator Performance"
        CALC1[Success Rate: 40.0%]
        CALC2[Test Cases: 15]
        CALC3[Files: 4]
    end
    
    subgraph "Student Performance"
        STU1[Success Rate: 58.3%]
        STU2[Test Cases: 12]
        STU3[Files: 4]
    end
    
    ATM1 --> CALC1
    CALC1 --> STU1
```

## 3. Error Type Distribution

```mermaid
pie title Error Distribution Across All Programs
    "Import Errors" : 41.2
    "Type Mismatches" : 29.4
    "Logic Errors" : 17.6
    "Collection Errors" : 11.8
```

## 4. Test Category Distribution

```mermaid
graph TD
    subgraph "ATM Tests"
        ATM_POS[Positive: 11 tests<br/>57.9%]
        ATM_NEG[Negative: 8 tests<br/>42.1%]
    end
    
    subgraph "Calculator Tests"
        CALC_POS[Positive: 6 tests<br/>40.0%]
        CALC_NEG[Negative: 9 tests<br/>60.0%]
    end
    
    subgraph "Student Tests"
        STU_POS[Positive: 6 tests<br/>50.0%]
        STU_NEG[Negative: 6 tests<br/>50.0%]
    end
```

## 5. Iteration Analysis

```mermaid
graph LR
    subgraph "Iteration 1"
        I1_ATM[ATM: 13 tests<br/>68.4%]
        I1_CALC[Calculator: 6 tests<br/>40.0%]
        I1_STU[Student: 6 tests<br/>50.0%]
    end
    
    subgraph "Iteration 2"
        I2_ATM[ATM: 6 tests<br/>31.6%]
        I2_CALC[Calculator: 9 tests<br/>60.0%]
        I2_STU[Student: 6 tests<br/>50.0%]
    end
    
    I1_ATM --> I2_ATM
    I1_CALC --> I2_CALC
    I1_STU --> I2_STU
```

## 6. Complexity Distribution

```mermaid
graph TD
    subgraph "Test Complexity Levels"
        SIMPLE[Simple Tests<br/>1-2 assertions<br/>84.8%]
        MEDIUM[Medium Tests<br/>3-5 assertions<br/>15.2%]
        COMPLEX[Complex Tests<br/>6+ assertions<br/>0.0%]
    end
    
    subgraph "Program Breakdown"
        ATM_COMP[ATM: 89.5% Simple<br/>10.5% Medium]
        CALC_COMP[Calculator: 80.0% Simple<br/>20.0% Medium]
        STU_COMP[Student: 83.3% Simple<br/>16.7% Medium]
    end
    
    SIMPLE --> ATM_COMP
    MEDIUM --> CALC_COMP
    COMPLEX --> STU_COMP
```

## 7. Success Rate Heatmap

```mermaid
graph TD
    subgraph "Success Rate Matrix"
        subgraph "ATM"
            ATM_OVERALL[Overall: 84.2%]
            ATM_POS_RATE[Positive: 84.6%]
            ATM_NEG_RATE[Negative: 83.3%]
            ATM_ITER0[Iteration 0: 84.6%]
            ATM_ITER1[Iteration 1: 83.3%]
        end
        
        subgraph "Calculator"
            CALC_OVERALL[Overall: 40.0%]
            CALC_POS_RATE[Positive: 0.0%]
            CALC_NEG_RATE[Negative: 66.7%]
            CALC_ITER0[Iteration 0: 0.0%]
            CALC_ITER1[Iteration 1: 66.7%]
        end
        
        subgraph "Student"
            STU_OVERALL[Overall: 58.3%]
            STU_POS_RATE[Positive: 50.0%]
            STU_NEG_RATE[Negative: 100.0%]
            STU_ITER0[Iteration 0: 66.7%]
            STU_ITER1[Iteration 1: 50.0%]
        end
    end
```

## 8. Test Generation Workflow

```mermaid
sequenceDiagram
    participant U as User
    participant S as System
    participant LLM as LLM Generator
    participant T as Test Executor
    participant F as Feedback Engine
    
    U->>S: Select Target Program
    S->>LLM: Generate Initial Tests
    LLM->>S: Return Test Cases
    S->>T: Execute Tests
    T->>S: Return Results
    S->>F: Analyze Failures
    F->>LLM: Provide Feedback
    LLM->>S: Generate Improved Tests
    S->>T: Execute New Tests
    T->>S: Return Results
    S->>U: Display Final Analysis
```

## 9. Performance Metrics Dashboard

```mermaid
graph TD
    subgraph "Key Performance Indicators"
        KPI1[Total Tests: 46]
        KPI2[Overall Success: 63.0%]
        KPI3[Files Generated: 12]
        KPI4[Execution Time: ~0.38s]
    end
    
    subgraph "Success Rates by Program"
        SR1[ATM: 84.2%]
        SR2[Calculator: 40.0%]
        SR3[Student: 58.3%]
    end
    
    subgraph "Error Distribution"
        ERR1[Import Issues: 41.2%]
        ERR2[Type Mismatches: 29.4%]
        ERR3[Logic Errors: 17.6%]
        ERR4[Collection Errors: 11.8%]
    end
    
    KPI1 --> SR1
    KPI2 --> SR2
    KPI3 --> SR3
    KPI4 --> ERR1
```

## 10. Improvement Recommendations

```mermaid
mindmap
  root((LLMFuzzTestGen<br/>Improvements))
    Import Management
      Standardize Import Statements
      Pre-execution Validation
      Case Sensitivity Handling
    Type Awareness
      Static Analysis Integration
      Return Type Detection
      Assertion Type Matching
    Feedback Loop
      Cross-iteration Learning
      Pattern Recognition
      Systematic Error Correction
    Category Differentiation
      Specialized Prompts
      Category-specific Validation
      Distinct Success Metrics
    Complexity Enhancement
      Medium Test Generation
      Multi-step Scenarios
      Integration Test Focus
```

## Usage Instructions

These Mermaid diagrams can be rendered in:
1. **GitHub Markdown** (automatically rendered)
2. **GitLab** (automatically rendered)
3. **Mermaid Live Editor** (https://mermaid.live/)
4. **VS Code** with Mermaid extension
5. **Research paper tools** that support Mermaid

## Diagram Descriptions

1. **Test Generation Pipeline Flow**: Shows the complete workflow from target programs to feedback integration
2. **Program Performance Comparison**: Visual comparison of the three programs' key metrics
3. **Error Type Distribution**: Pie chart showing failure categorization
4. **Test Category Distribution**: Breakdown of positive vs negative tests across programs
5. **Iteration Analysis**: Comparison of test distribution across iterations
6. **Complexity Distribution**: Test complexity levels and program breakdown
7. **Success Rate Heatmap**: Matrix view of success rates across different dimensions
8. **Test Generation Workflow**: Sequence diagram of the iterative process
9. **Performance Metrics Dashboard**: Key performance indicators and metrics
10. **Improvement Recommendations**: Mind map of suggested enhancements

These diagrams provide comprehensive visual representations of your research findings and can be directly embedded in research papers, presentations, and documentation.
