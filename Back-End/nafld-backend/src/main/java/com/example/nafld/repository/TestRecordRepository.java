package com.example.nafld.repository;

import com.example.nafld.model.TestRecord;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import java.util.List;

@Repository
public interface TestRecordRepository extends JpaRepository<TestRecord, Long> {
    // Hastanin tum tahlillerini tarihe gore azalan sekilde getirir (En yeni en uste)
    List<TestRecord> findByPatientIdOrderByRecordDateDesc(Long patientId);
}
