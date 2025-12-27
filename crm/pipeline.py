class CRMPipeline:
    def __init__(self, stages):
        self.stages = stages

    def validate_stage(self, stage):
        if stage not in self.stages:
            raise ValueError("Invalid pipeline stage")

    def move_deal(self, deal_id, new_stage):
        self.validate_stage(new_stage)
        return {
            "deal_id": deal_id,
            "new_stage": new_stage,
            "status": "updated"
        }
