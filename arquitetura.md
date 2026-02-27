## 🏗️ Arquitetura de Fluxo Refinada


```mermaid
graph TD
    %% Estilos
    classDef determ fill:#f9f9f9,stroke:#333,stroke-width:2px;
    classDef probab fill:#e1f5fe,stroke:#01579b,stroke-width:2px,stroke-dasharray: 5 5;
    classDef agent fill:#fff4dd,stroke:#d4a017,stroke-width:2px;
    classDef tool fill:#e8f5e9,stroke:#2e7d32,stroke-width:1px;

    subgraph Interface_Python [Interface & Controle]
        UI[User UI: Toggle & Inputs]
        VAL[Validador de Parâmetros]
        IP[Input Padrão: System Prompt]
        IC[Input Custom: Atributos Técnicos]
    end 

    subgraph Nucleo_IA [Lógica do Agente LLM]
        A{{Agente Especialista em Nano Banana}}
        KB[(Base de Conhecimento: Estilos & Materiais)]
        A --- KB
    end

    subgraph Entrega [Saída]
        O[/Output: Prompt Otimizado/]
    end

    %% Fluxo
    UI --> VAL
    VAL --> IP & IC
    IP & IC --> A
    A --> O
    O -- "Feedback/Refinamento" --> UI

    %% Aplicação de Estilos
    class UI,VAL,IP,IC激 determ;
    class A agent;
    class O probab;
    class KB tool;
```

---

## 🐍 Script Python: Expansão de Features
### Itens de Input Customizável (Novas Opções)

| **Categoria**             | **Opções Sugeridas (Dropdown/Type)**                                                 |
| ------------------------- | ------------------------------------------------------------------------------------ |
| **Horário/Clima**         | Golden Hour, Blue Hour, Dia Nublado (difusa), Noite Estrelada, Pós-chuva (reflexos). |
| **Nível de Detalhe**      | Hyper-realistic, Raw Photo, Editorial de Arquitetura, Maquete Volumétrica.           |
| **Materiais de Destaque** | Concreto ripado, Madeira carbonizada (Shou Sugi Ban), Vidro canelado, Corten.        |
| **Vegetação (Landscape)** | Tropical, Temperada, Desértica, Jardim Vertical, Sem vegetação.                      |
| **Presença Humana**       | Sem pessoas (vazio), Silhuetas desfocadas, Lifestyle familiar.                       |

---

## 🤖 Definição do Agente

### Resources (Recursos)

- **Vade Mecum de Materiais PBR:** Conhecimento técnico sobre como a luz interage com superfícies (Reflectance, Roughness).
- **Enciclopédia de Estilos:** Do Minimalismo Japonês ao High-Tech de Norman Foster.
- **Manual de Composição Fotográfica:** Regra dos terços, simetria axial e profundidade de campo.
- **Léxico Nano Banana:** Entendimento de que o modelo prioriza descrições espaciais claras e suporta textos em imagem (ex: placas de sinalização ou logos em fachadas).

### Tools (Ferramentas)
- **Calculadora de Aspect Ratio:** Para sugerir a resolução ideal baseada no tipo de câmera/ângulo (ex: 9:16 para redes sociais, 3:2 para portfólio).
- **Gerador de Seed Determinística:** Se o usuário quiser manter a consistência em refinamentos.

---

## 📜 System Instructions
Vide o arquivo system_instructions.md

---
