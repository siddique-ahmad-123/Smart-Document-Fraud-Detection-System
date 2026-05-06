package com.frauddetection.model;

import java.util.List;
import java.util.Map;

public class AnalysisResponse {

    private boolean fraud;
    private int score;
    private String risk;
    private List<String> reasons;
    private Map<String, Integer> details;

    public AnalysisResponse() {
    }

    public AnalysisResponse(boolean fraud, int score, String risk, List<String> reasons, Map<String, Integer> details) {
        this.fraud = fraud;
        this.score = score;
        this.risk = risk;
        this.reasons = reasons;
        this.details = details;
    }

    public boolean isFraud() {
        return fraud;
    }

    public void setFraud(boolean fraud) {
        this.fraud = fraud;
    }

    public int getScore() {
        return score;
    }

    public void setScore(int score) {
        this.score = score;
    }

    public String getRisk() {
        return risk;
    }

    public void setRisk(String risk) {
        this.risk = risk;
    }

    public List<String> getReasons() {
        return reasons;
    }

    public void setReasons(List<String> reasons) {
        this.reasons = reasons;
    }

    public Map<String, Integer> getDetails() {
        return details;
    }

    public void setDetails(Map<String, Integer> details) {
        this.details = details;
    }
}
