from crm.pipeline import CRMPipeline
from crm.lead_intake import qualify_lead
from dashboards.kpi_calculator import calculate_kpis

pipeline = CRMPipeline([
    "Lead Captured", "Qualified", "Proposal Sent",
    "Negotiation", "Closed Won", "Closed Lost"
])

lead = {"budget": True, "decision_maker": True, "timeline": False}
stage = qualify_lead(lead)

deal_update = pipeline.move_deal("D-001", stage)
print(deal_update)
