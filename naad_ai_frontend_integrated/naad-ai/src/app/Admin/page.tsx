"use client";

import { useEffect, useState } from "react";

type Event = {
  emotion: string;
  risk_score: number;
  timestamp: string;
};

export default function AdminPage() {
  const [events, setEvents] = useState<Event[]>([]);
  const [loading, setLoading] = useState(true);

  async function loadEvents() {
    try {
      const response = await fetch(
        "http://127.0.0.1:8000/api/admin/monitor"
      );

      const data = await response.json();

      if (data.status === "success") {
        setEvents(data.events || []);
      }
    } catch (error) {
      console.error("Failed to load admin data:", error);
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    loadEvents();

    const interval = setInterval(loadEvents, 3000);

    return () => clearInterval(interval);
  }, []);

  const highRiskEvents = events.filter(
    (event) => event.risk_score >= 0.4
  );

  return (
    <main className="min-h-screen bg-surface p-6 dark:bg-night">
      <div className="mx-auto max-w-5xl">

        <div className="mb-8">
          <h1 className="text-3xl font-semibold">
            NAAD Admin Monitor
          </h1>

          <p className="mt-2 text-sm text-ink-mute">
            Internal emotional wellbeing monitoring
          </p>
        </div>

        {highRiskEvents.length > 0 && (
          <div className="mb-6 rounded-2xl border border-red-300 bg-red-50 p-5 dark:border-red-900 dark:bg-red-950">
            <div className="flex items-center gap-3">
              <span className="text-2xl">🚨</span>

              <div>
                <h2 className="font-semibold text-red-700 dark:text-red-300">
                  High Risk Alert
                </h2>

                <p className="text-sm text-red-600 dark:text-red-400">
                  {highRiskEvents.length} high-risk event(s) detected.
                </p>
              </div>
            </div>
          </div>
        )}

        <div className="grid gap-4 sm:grid-cols-3 mb-8">

          <div className="rounded-2xl bg-white p-5 shadow-sm dark:bg-night-raised">
            <p className="text-sm text-ink-mute">
              Total Events
            </p>

            <p className="mt-2 text-3xl font-semibold">
              {events.length}
            </p>
          </div>

          <div className="rounded-2xl bg-white p-5 shadow-sm dark:bg-night-raised">
            <p className="text-sm text-ink-mute">
              High Risk
            </p>

            <p className="mt-2 text-3xl font-semibold text-red-500">
              {highRiskEvents.length}
            </p>
          </div>

          <div className="rounded-2xl bg-white p-5 shadow-sm dark:bg-night-raised">
            <p className="text-sm text-ink-mute">
              Alert Threshold
            </p>

            <p className="mt-2 text-3xl font-semibold">
              0.40
            </p>
          </div>

        </div>

        <div className="rounded-2xl bg-white shadow-sm dark:bg-night-raised">

          <div className="border-b p-5 dark:border-night-line">
            <h2 className="font-semibold">
              Recent Emotional Signals
            </h2>

            <p className="mt-1 text-sm text-ink-mute">
              User messages are intentionally not displayed.
            </p>
          </div>

          {loading ? (
            <div className="p-6 text-sm text-ink-mute">
              Loading...
            </div>
          ) : events.length === 0 ? (
            <div className="p-6 text-sm text-ink-mute">
              No monitoring data yet.
            </div>
          ) : (
            <div className="divide-y dark:divide-night-line">

              {[...events].reverse().map((event, index) => {

                const highRisk = event.risk_score >= 0.4;

                return (
                  <div
                    key={`${event.timestamp}-${index}`}
                    className="flex items-center justify-between p-5"
                  >

                    <div className="flex items-center gap-4">

                      <div className="text-xl">
                        {highRisk ? "🚨" : "🟢"}
                      </div>

                      <div>
                        <p className="font-medium">
                          {event.emotion}
                        </p>

                        <p className="text-xs text-ink-mute">
                          {new Date(
                            event.timestamp
                          ).toLocaleString()}
                        </p>
                      </div>

                    </div>

                    <div className="text-right">

                      <p
                        className={
                          highRisk
                            ? "font-semibold text-red-500"
                            : "font-medium"
                        }
                      >
                        {event.risk_score.toFixed(3)}
                      </p>

                      <p className="text-xs text-ink-mute">
                        Risk Score
                      </p>

                    </div>

                  </div>
                );
              })}

            </div>
          )}

        </div>

      </div>
    </main>
  );
}