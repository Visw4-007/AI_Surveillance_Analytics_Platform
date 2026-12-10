# services/analytics_service.py

from analytics.visitor_counter import VisitorCounter
from analytics.dwell_time_analyzer import DwellTimeAnalyzer
from analytics.reentry_detector import ReEntryDetector
from analytics.heatmap_generator import HeatmapGenerator
from analytics.anomaly_detector import AnomalyDetector
from analytics.event_manager import EventManager


class AnalyticsService:

    def __init__(self):
        self.visitor_counter = VisitorCounter()
        self.dwell_analyzer = DwellTimeAnalyzer()
        self.reentry_detector = ReEntryDetector()
        self.heatmap = HeatmapGenerator()
        self.anomaly_detector = AnomalyDetector()
        self.event_manager = EventManager()

    def update(self, detections):
        """
        Update all analytics modules with latest pipeline output.
        """
        visitor_stats = self.visitor_counter.update(detections)
        dwell_stats = self.dwell_analyzer.update(detections)
        reentries = self.reentry_detector.update(detections)
        heatmap_data = self.heatmap.update(detections)
        anomaly = self.anomaly_detector.check(detections)

        if anomaly:
            self.event_manager.push_event(anomaly)

        return {
            "visitor_stats": visitor_stats,
            "dwell_stats": dwell_stats,
            "reentries": reentries,
            "anomaly": anomaly,
        }

    def get_events(self):
        return self.event_manager.get_events()