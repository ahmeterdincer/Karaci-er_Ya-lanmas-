package com.example.nafld.service;

import com.example.nafld.dto.PredictionRequestA;
import com.example.nafld.dto.PredictionRequestB;
import com.example.nafld.dto.PredictionResponseDto;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.http.MediaType;
import org.springframework.stereotype.Service;
import org.springframework.web.client.RestClient;

@Service
public class PythonIntegrationService {

    @Value("${python.api.url}")
    private String pythonApiUrl;

    private final RestClient restClient;

    public PythonIntegrationService() {
        this.restClient = RestClient.create();
    }

    public PredictionResponseDto predictScenarioA(PredictionRequestA requestData) {
        return restClient.post()
                .uri(pythonApiUrl)
                .contentType(MediaType.APPLICATION_JSON)
                .body(requestData)
                .retrieve()
                .body(PredictionResponseDto.class);
    }

    public PredictionResponseDto predictScenarioB(PredictionRequestB requestData) {
        return restClient.post()
                .uri(pythonApiUrl)
                .contentType(MediaType.APPLICATION_JSON)
                .body(requestData)
                .retrieve()
                .body(PredictionResponseDto.class);
    }
}
