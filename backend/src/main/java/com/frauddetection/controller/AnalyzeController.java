package com.frauddetection.controller;

import com.frauddetection.model.AnalysisRecord;
import com.frauddetection.model.AnalysisResponse;
import com.frauddetection.service.FraudAnalysisService;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.http.MediaType;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.multipart.MultipartFile;

import java.util.List;
import java.util.Map;

@RestController
@RequestMapping("/api")
public class AnalyzeController {

    private static final Logger logger = LoggerFactory.getLogger(AnalyzeController.class);

    private final FraudAnalysisService fraudAnalysisService;

    public AnalyzeController(FraudAnalysisService fraudAnalysisService) {
        this.fraudAnalysisService = fraudAnalysisService;
    }

    /**
     * Analyze text for fraud indicators.
     */
    @PostMapping(value = "/analyze/text", consumes = MediaType.APPLICATION_JSON_VALUE)
    public ResponseEntity<AnalysisResponse> analyzeText(@RequestBody Map<String, String> request) {
        String text = request.get("text");
        if (text == null || text.trim().isEmpty()) {
            return ResponseEntity.badRequest().build();
        }

        logger.info("Received text analysis request ({} chars)", text.length());
        AnalysisResponse response = fraudAnalysisService.analyzeText(text.trim());
        return ResponseEntity.ok(response);
    }

    /**
     * Analyze an uploaded file for fraud indicators.
     */
    @PostMapping(value = "/analyze/file", consumes = MediaType.MULTIPART_FORM_DATA_VALUE)
    public ResponseEntity<AnalysisResponse> analyzeFile(@RequestParam("file") MultipartFile file) {
        if (file.isEmpty()) {
            return ResponseEntity.badRequest().build();
        }

        logger.info("Received file analysis request: {}", file.getOriginalFilename());

        try {
            AnalysisResponse response = fraudAnalysisService.analyzeFile(file);
            return ResponseEntity.ok(response);
        } catch (Exception e) {
            logger.error("File analysis failed", e);
            throw new RuntimeException("File analysis failed: " + e.getMessage());
        }
    }

    /**
     * Get recent analysis results.
     */
    @GetMapping("/results")
    public ResponseEntity<List<AnalysisRecord>> getRecentResults() {
        return ResponseEntity.ok(fraudAnalysisService.getRecentResults());
    }

    /**
     * Health check endpoint.
     */
    @GetMapping("/health")
    public ResponseEntity<Map<String, String>> health() {
        return ResponseEntity.ok(Map.of(
                "status", "healthy",
                "service", "fraud-detection-backend"));
    }
}
