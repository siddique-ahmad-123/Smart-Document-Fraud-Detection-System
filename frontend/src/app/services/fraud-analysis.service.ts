import { Injectable } from '@angular/core';
import { HttpClient, HttpErrorResponse } from '@angular/common/http';
import { Observable, throwError } from 'rxjs';
import { catchError } from 'rxjs/operators';
import { AnalysisResponse, AnalysisRecord } from '../models/analysis.model';
import { environment } from '../../environments/environment';

@Injectable({
  providedIn: 'root'
})
export class FraudAnalysisService {

  private apiUrl = environment.apiUrl;

  constructor(private http: HttpClient) {}

  analyzeText(text: string): Observable<AnalysisResponse> {
    return this.http.post<AnalysisResponse>(`${this.apiUrl}/analyze/text`, { text })
      .pipe(catchError(this.handleError));
  }

  analyzeFile(file: File): Observable<AnalysisResponse> {
    const formData = new FormData();
    formData.append('file', file);
    return this.http.post<AnalysisResponse>(`${this.apiUrl}/analyze/file`, formData)
      .pipe(catchError(this.handleError));
  }

  getRecentResults(): Observable<AnalysisRecord[]> {
    return this.http.get<AnalysisRecord[]>(`${this.apiUrl}/results`)
      .pipe(catchError(this.handleError));
  }

  private handleError(error: HttpErrorResponse): Observable<never> {
    let message = 'An unexpected error occurred.';
    if (error.error instanceof ErrorEvent) {
      message = `Client error: ${error.error.message}`;
    } else if (error.error?.error) {
      message = error.error.error;
    } else if (error.status === 0) {
      message = 'Cannot connect to the server. Please ensure the backend is running.';
    } else {
      message = `Server error (${error.status}): ${error.statusText}`;
    }
    return throwError(() => new Error(message));
  }
}
