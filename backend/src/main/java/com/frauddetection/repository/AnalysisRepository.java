package com.frauddetection.repository;

import com.frauddetection.model.AnalysisRecord;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import java.util.List;

@Repository
public interface AnalysisRepository extends JpaRepository<AnalysisRecord, Long> {
    List<AnalysisRecord> findTop20ByOrderByAnalyzedAtDesc();
}
