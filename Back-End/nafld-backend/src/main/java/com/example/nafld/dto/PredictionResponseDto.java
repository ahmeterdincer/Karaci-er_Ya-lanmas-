package com.example.nafld.dto;

public class PredictionResponseDto {
    private String model_used;
    private double risk_score_percentage;
    private int status;
    private String advice;

    public String getModel_used() { return model_used; }
    public void setModel_used(String model_used) { this.model_used = model_used; }

    public double getRisk_score_percentage() { return risk_score_percentage; }
    public void setRisk_score_percentage(double risk_score_percentage) { this.risk_score_percentage = risk_score_percentage; }

    public int getStatus() { return status; }
    public void setStatus(int status) { this.status = status; }

    public String getAdvice() { return advice; }
    public void setAdvice(String advice) { this.advice = advice; }
}
