# Container Security & Traffic Analysis Dashboard  
**CECS 478 Final Project - Combined Alpha-Beta Integrated Release**

A real-time security monitoring tool that visualizes container network traffic and detects suspicious activity.

## 🚀 Quick Start

### One-Command Setup & Demo
```bash
# Clone and run (complete in < 2 minutes)
git clone https://github.com/vaykfc-blip/container-traffic-dashboard
cd container-traffic-dashboard

# Single command to start everything and run demo
make up && make demo
┌─────────────────┐     REST API      ┌─────────────────┐     Traffic Gen  ┌─────────────────┐
│   Dashboard     │◀────────────────▶│   Web App       │◀───────────────▶│   Mock          │
│   (Port 5000)   │                   │   (Port 8080)   │                  │   Services      │
│                 │                   │                 │                  │                 │
│ • Real-time UI  │                   │ • Traffic       │                  │ • Redis         │
│ • Monitoring    │                   │   Generation    │                  │ • Simulated     │
│ • Alerting      │                   │ • API Endpoints │                  │   Containers    │
└─────────────────┘                   └─────────────────┘                  └─────────────────┘
         │                                                                         │
         ▼                                                                         ▼
┌─────────────────┐                                                  ┌─────────────────┐
│   Observability │                                                  │   Security      │
│   • Logs        │                                                  │   • Detection   │
│   • Metrics     │                                                  │   • Hardening   │
│   • Dashboards  │                                                  │   • Validation  │
└─────────────────┘                                                  └─────────────────┘