import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { FraudAnalysisService } from './services/fraud-analysis.service';
import { AnalysisResponse, AnalysisRecord } from './models/analysis.model';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './app.component.html',
  styleUrls: ['./app.component.css']
})
export class AppComponent {
  // Input state
  textInput = '';
  selectedFile: File | null = null;
  fileName = '';
  activeTab: 'text' | 'file' = 'text';

  // Analysis state
  isLoading = false;
  result: AnalysisResponse | null = null;
  errorMessage = '';

  // History
  recentResults: AnalysisRecord[] = [];
  showHistory = false;

  constructor(private analysisService: FraudAnalysisService) {}

  switchTab(tab: 'text' | 'file'): void {
    this.activeTab = tab;
    this.clearResult();
  }

  onFileSelected(event: Event): void {
    const input = event.target as HTMLInputElement;
    if (input.files && input.files.length > 0) {
      this.selectedFile = input.files[0];
      this.fileName = this.selectedFile.name;
    }
  }

  removeFile(): void {
    this.selectedFile = null;
    this.fileName = '';
  }

  analyze(): void {
    this.clearResult();

    if (this.activeTab === 'text') {
      if (!this.textInput.trim()) {
        this.errorMessage = 'Please enter some text to analyze.';
        return;
      }
      this.isLoading = true;
      this.analysisService.analyzeText(this.textInput.trim()).subscribe({
        next: (res) => this.handleResult(res),
        error: (err) => this.handleError(err)
      });
    } else {
      if (!this.selectedFile) {
        this.errorMessage = 'Please select a file to analyze.';
        return;
      }
      this.isLoading = true;
      this.analysisService.analyzeFile(this.selectedFile).subscribe({
        next: (res) => this.handleResult(res),
        error: (err) => this.handleError(err)
      });
    }
  }

  loadHistory(): void {
    this.showHistory = !this.showHistory;
    if (this.showHistory) {
      this.analysisService.getRecentResults().subscribe({
        next: (records) => this.recentResults = records,
        error: () => this.recentResults = []
      });
    }
  }

  getRiskClass(risk: string): string {
    switch (risk?.toLowerCase()) {
      case 'high': return 'risk-high';
      case 'medium': return 'risk-medium';
      default: return 'risk-low';
    }
  }

  getScoreColor(score: number): string {
    if (score >= 60) return '#ff4757';
    if (score >= 30) return '#ffa502';
    return '#2ed573';
  }

  getScoreGradient(score: number): string {
    const color = this.getScoreColor(score);
    return `conic-gradient(${color} ${score * 3.6}deg, rgba(255,255,255,0.1) ${score * 3.6}deg)`;
  }

  highlightSuspiciousWords(text: string): string {
    const keywords = [
      'fake', 'edited', 'tampered', 'duplicate', 'mismatch',
      'forged', 'counterfeit', 'fabricated', 'falsified', 'altered',
      'manipulated', 'fraudulent', 'unauthorized', 'suspicious', 'irregular',
      'photoshopped', 'cloned', 'replica'
    ];
    let highlighted = this.escapeHtml(text);
    keywords.forEach(keyword => {
      const regex = new RegExp(`(${keyword})`, 'gi');
      highlighted = highlighted.replace(regex, '<mark class="highlight">$1</mark>');
    });
    return highlighted;
  }

  private escapeHtml(text: string): string {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
  }

  private handleResult(res: AnalysisResponse): void {
    this.result = res;
    this.isLoading = false;
  }

  private handleError(err: Error): void {
    this.errorMessage = err.message;
    this.isLoading = false;
  }

  private clearResult(): void {
    this.result = null;
    this.errorMessage = '';
  }
}
