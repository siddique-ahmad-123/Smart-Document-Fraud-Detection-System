package com.frauddetection.service;

import com.frauddetection.model.AnalysisRecord;
import com.frauddetection.model.AnalysisResponse;
import com.frauddetection.repository.AnalysisRepository;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.core.io.ByteArrayResource;
import org.springframework.http.MediaType;
import org.springframework.http.client.MultipartBodyBuilder;
import org.springframework.stereotype.Service;
import org.springframework.web.multipart.MultipartFile;
import org.springframework.web.reactive.function.BodyInserters;
import org.springframework.web.reactive.function.client.WebClient;
import org.springframework.web.reactive.function.client.WebClientResponseException;

import java.io.IOException;
import java.util.Collections;
import java.util.List;
import java.util.Map;

@Service
public class FraudAnalysisService {

    private static final Logger logger = LoggerFactory.getLogger(FraudAnalysisService.class);

    private final WebClient mlWebClient;
    private final AnalysisRepository analysisRepository;

    public FraudAnalysisService(WebClient mlWebClient, AnalysisRepository analysisRepository) {
        this.mlWebClient = mlWebClient;
        this.analysisRepository = analysisRepository;
    }

    public AnalysisResponse analyzeText(String text) {
        logger.info("Analyzing text input ({} chars)", text.length());

        try {
            AnalysisResponse response = mlWebClient.post()
                    .uri("/analyze")
                    .contentType(MediaType.APPLICATION_JSON)
                    .bodyValue(Map.of("text", text))
                    .retrieve()
                    .bodyToMono(AnalysisResponse.class)
                    .block();

            if (response != null) {
                saveRecord(text, null, response);
            }

            return response;

        } catch (WebClientResponseException e) {
            logger.error("ML service error: {} - {}", e.getStatusCode(), e.getResponseBodyAsString());
            throw new RuntimeException("ML service returned an error: " + e.getMessage());
        } catch (Exception e) {
            logger.error("Failed to connect to ML service", e);
            throw new RuntimeException(
                    "Unable to reach the ML analysis service. Ensure it is running on the configured URL.");
        }
    }

    public AnalysisResponse analyzeFile(MultipartFile file) throws IOException {
        logger.info("Analyzing file: {} ({} bytes)", file.getOriginalFilename(), file.getSize());

        try {
            MultipartBodyBuilder builder = new MultipartBodyBuilder();
            builder.part("file", new ByteArrayResource(file.getBytes()) {
                @Override
                public String getFilename() {
                    return file.getOriginalFilename();
                }
            }).contentType(MediaType.APPLICATION_OCTET_STREAM);

            AnalysisResponse response = mlWebClient.post()
                    .uri("/analyze")
                    .contentType(MediaType.MULTIPART_FORM_DATA)
                    .body(BodyInserters.fromMultipartData(builder.build()))
                    .retrieve()
                    .bodyToMono(AnalysisResponse.class)
                    .block();

            if (response != null) {
                saveRecord(null, file.getOriginalFilename(), response);
            }

            return response;

        } catch (WebClientResponseException e) {
            logger.error("ML service error: {} - {}", e.getStatusCode(), e.getResponseBodyAsString());
            throw new RuntimeException("ML service returned an error: " + e.getMessage());
        } catch (Exception e) {
            logger.error("Failed to connect to ML service", e);
            throw new RuntimeException(
                    "Unable to reach the ML analysis service. Ensure it is running on the configured URL.");
        }
    }

    public List<AnalysisRecord> getRecentResults() {
        return analysisRepository.findTop20ByOrderByAnalyzedAtDesc();
    }

    private void saveRecord(String text, String fileName, AnalysisResponse response) {
        try {
            AnalysisRecord record = new AnalysisRecord();
            record.setInputText(text != null ? text.substring(0, Math.min(text.length(), 500)) : null);
            record.setFileName(fileName);
            record.setFraud(response.isFraud());
            record.setScore(response.getScore());
            record.setRisk(response.getRisk());
            record.setReasons(String.join("; ", response.getReasons()));
            analysisRepository.save(record);
            logger.info("Analysis result saved to database");
        } catch (Exception e) {
            logger.warn("Failed to save analysis record: {}", e.getMessage());
        }
    }
}
