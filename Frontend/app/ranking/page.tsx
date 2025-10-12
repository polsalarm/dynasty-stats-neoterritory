"use client"

import { useState } from "react"
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card"
import { Button } from "@/components/ui/button"
import { Award, TrendingUp, TrendingDown, Minus, ChevronDown, ChevronUp } from "lucide-react"
import { cn } from "@/lib/utils"

// Mock data - in a real app, this would come from your JSON files
const mockRankings = [
  {
    rank: 1,
    name: "Maria Santos",
    position: "Governor",
    location: "Metro Manila",
    rating: 9.2,
    projects: 24,
    totalFunding: 185000000,
    trend: "up",
    connections: 15,
  },
  {
    rank: 2,
    name: "Juan Dela Cruz",
    position: "Mayor",
    location: "Cebu City",
    rating: 8.8,
    projects: 18,
    totalFunding: 142000000,
    trend: "up",
    connections: 12,
  },
  {
    rank: 3,
    name: "Pedro Reyes",
    position: "Congressman",
    location: "Davao Region",
    rating: 8.5,
    projects: 16,
    totalFunding: 128000000,
    trend: "same",
    connections: 10,
  },
  {
    rank: 4,
    name: "Ana Garcia",
    position: "Vice Governor",
    location: "Iloilo Province",
    rating: 8.1,
    projects: 14,
    totalFunding: 98000000,
    trend: "up",
    connections: 9,
  },
  {
    rank: 5,
    name: "Carlos Mendoza",
    position: "Mayor",
    location: "Baguio City",
    rating: 7.9,
    projects: 12,
    totalFunding: 87000000,
    trend: "down",
    connections: 8,
  },
  {
    rank: 6,
    name: "Rosa Fernandez",
    position: "Congresswoman",
    location: "Pampanga",
    rating: 7.6,
    projects: 11,
    totalFunding: 76000000,
    trend: "same",
    connections: 7,
  },
  {
    rank: 7,
    name: "Miguel Torres",
    position: "Governor",
    location: "Batangas",
    rating: 7.3,
    projects: 10,
    totalFunding: 68000000,
    trend: "up",
    connections: 8,
  },
  {
    rank: 8,
    name: "Elena Cruz",
    position: "Mayor",
    location: "Bacolod City",
    rating: 7.0,
    projects: 9,
    totalFunding: 59000000,
    trend: "down",
    connections: 6,
  },
]

export default function RankingPage() {
  const [sortBy, setSortBy] = useState<"rating" | "projects" | "funding">("rating")
  const [expandedRank, setExpandedRank] = useState<number | null>(null)

  const getTrendIcon = (trend: string) => {
    switch (trend) {
      case "up":
        return <TrendingUp className="w-4 h-4 text-green-500" />
      case "down":
        return <TrendingDown className="w-4 h-4 text-red-500" />
      default:
        return <Minus className="w-4 h-4 text-muted-foreground" />
    }
  }

  const getRankBadgeColor = (rank: number) => {
    if (rank === 1) return "bg-yellow-500/20 text-yellow-500 border-yellow-500/50"
    if (rank === 2) return "bg-gray-400/20 text-gray-400 border-gray-400/50"
    if (rank === 3) return "bg-orange-600/20 text-orange-600 border-orange-600/50"
    return "bg-muted text-muted-foreground border-border"
  }

  return (
    <main className="min-h-screen py-12">
      <div className="container mx-auto px-4 space-y-8">
        {/* Header */}
        <div className="space-y-4">
          <h1 className="text-4xl md:text-5xl font-bold tracking-tight">Political Rankings</h1>
          <p className="text-xl text-muted-foreground leading-relaxed max-w-3xl">
            Rankings based on project involvement, funding allocation, and political dynasty connections
          </p>
        </div>

        {/* Sort Controls */}
        <Card className="border-border bg-card">
          <CardHeader>
            <CardTitle className="text-lg">Sort Rankings By</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="flex flex-wrap gap-2">
              <Button
                variant={sortBy === "rating" ? "default" : "outline"}
                onClick={() => setSortBy("rating")}
                className="bg-transparent"
              >
                Rating Score
              </Button>
              <Button
                variant={sortBy === "projects" ? "default" : "outline"}
                onClick={() => setSortBy("projects")}
                className="bg-transparent"
              >
                Number of Projects
              </Button>
              <Button
                variant={sortBy === "funding" ? "default" : "outline"}
                onClick={() => setSortBy("funding")}
                className="bg-transparent"
              >
                Total Funding
              </Button>
            </div>
          </CardContent>
        </Card>

        {/* Rankings List */}
        <div className="space-y-4">
          {mockRankings.map((person) => (
            <Card key={person.rank} className="border-border bg-card hover:bg-card/80 transition-colors">
              <CardContent className="p-6">
                <div className="flex flex-col lg:flex-row lg:items-center gap-4">
                  {/* Rank Badge */}
                  <div className="flex items-center gap-4">
                    <div
                      className={cn(
                        "w-16 h-16 rounded-full flex items-center justify-center border-2 font-bold text-2xl shrink-0",
                        getRankBadgeColor(person.rank),
                      )}
                    >
                      {person.rank}
                    </div>

                    {/* Person Info */}
                    <div className="space-y-1 flex-1 lg:hidden">
                      <div className="flex items-center gap-2 flex-wrap">
                        <h3 className="text-xl font-bold">{person.name}</h3>
                        {getTrendIcon(person.trend)}
                      </div>
                      <p className="text-sm text-muted-foreground">{person.position}</p>
                      <p className="text-sm text-muted-foreground">{person.location}</p>
                    </div>
                  </div>

                  {/* Desktop Person Info */}
                  <div className="hidden lg:block space-y-1 flex-1">
                    <div className="flex items-center gap-2">
                      <h3 className="text-xl font-bold">{person.name}</h3>
                      {getTrendIcon(person.trend)}
                    </div>
                    <p className="text-sm text-muted-foreground">
                      {person.position} • {person.location}
                    </p>
                  </div>

                  {/* Stats Grid */}
                  <div className="grid grid-cols-2 lg:grid-cols-4 gap-4 lg:gap-6">
                    <div className="space-y-1">
                      <p className="text-xs text-muted-foreground uppercase tracking-wide">Rating</p>
                      <p className="text-2xl font-bold text-primary">{person.rating}</p>
                    </div>
                    <div className="space-y-1">
                      <p className="text-xs text-muted-foreground uppercase tracking-wide">Projects</p>
                      <p className="text-2xl font-bold text-accent">{person.projects}</p>
                    </div>
                    <div className="space-y-1">
                      <p className="text-xs text-muted-foreground uppercase tracking-wide">Funding</p>
                      <p className="text-2xl font-bold text-chart-3">₱{(person.totalFunding / 1000000).toFixed(0)}M</p>
                    </div>
                    <div className="space-y-1">
                      <p className="text-xs text-muted-foreground uppercase tracking-wide">Connections</p>
                      <p className="text-2xl font-bold text-chart-4">{person.connections}</p>
                    </div>
                  </div>

                  {/* Expand Button */}
                  <Button
                    variant="ghost"
                    size="icon"
                    onClick={() => setExpandedRank(expandedRank === person.rank ? null : person.rank)}
                    className="lg:ml-4"
                  >
                    {expandedRank === person.rank ? (
                      <ChevronUp className="w-5 h-5" />
                    ) : (
                      <ChevronDown className="w-5 h-5" />
                    )}
                  </Button>
                </div>

                {/* Expanded Details */}
                {expandedRank === person.rank && (
                  <div className="mt-6 pt-6 border-t border-border space-y-4">
                    <div className="grid md:grid-cols-2 gap-4">
                      <div className="space-y-2">
                        <h4 className="font-semibold text-sm text-muted-foreground uppercase tracking-wide">
                          Performance Metrics
                        </h4>
                        <div className="space-y-2">
                          <div className="flex justify-between items-center">
                            <span className="text-sm">Average Project Value</span>
                            <span className="font-semibold">
                              ₱{(person.totalFunding / person.projects / 1000000).toFixed(1)}M
                            </span>
                          </div>
                          <div className="flex justify-between items-center">
                            <span className="text-sm">Connection Density</span>
                            <span className="font-semibold">{(person.connections / person.projects).toFixed(2)}</span>
                          </div>
                        </div>
                      </div>
                      <div className="space-y-2">
                        <h4 className="font-semibold text-sm text-muted-foreground uppercase tracking-wide">
                          Dynasty Impact
                        </h4>
                        <p className="text-sm leading-relaxed">
                          This official has {person.connections} direct political dynasty connections, correlating with
                          a {((person.connections / 15) * 100).toFixed(0)}% influence score on project allocation
                          decisions.
                        </p>
                      </div>
                    </div>
                  </div>
                )}
              </CardContent>
            </Card>
          ))}
        </div>

        {/* Legend */}
        <Card className="border-border bg-card">
          <CardHeader>
            <div className="flex items-center gap-2">
              <Award className="w-5 h-5 text-primary" />
              <CardTitle className="text-lg">Rating Methodology</CardTitle>
            </div>
          </CardHeader>
          <CardContent className="space-y-4">
            <p className="text-sm text-muted-foreground leading-relaxed">
              Rankings are calculated based on multiple factors including number of projects initiated, total funding
              allocated, political dynasty connections, and project completion rates. Higher scores indicate stronger
              influence in government project allocation.
            </p>
            <div className="flex flex-wrap gap-4 text-sm">
              <div className="flex items-center gap-2">
                <TrendingUp className="w-4 h-4 text-green-500" />
                <span className="text-muted-foreground">Ranking improved</span>
              </div>
              <div className="flex items-center gap-2">
                <TrendingDown className="w-4 h-4 text-red-500" />
                <span className="text-muted-foreground">Ranking decreased</span>
              </div>
              <div className="flex items-center gap-2">
                <Minus className="w-4 h-4 text-muted-foreground" />
                <span className="text-muted-foreground">No change</span>
              </div>
            </div>
          </CardContent>
        </Card>
      </div>
    </main>
  )
}
