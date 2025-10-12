"use client"

import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Badge } from "@/components/ui/badge"
import { Network, TrendingUp } from "lucide-react"

interface ConnectionNetworkProps {
  location: string
}

// Mock data - in a real app, this would come from your JSON files
const mockConnections = [
  {
    name: "Juan Dela Cruz",
    position: "Mayor",
    connections: 8,
    fundingChance: 85,
    dynasty: "Dela Cruz Family",
  },
  {
    name: "Maria Santos",
    position: "Governor",
    connections: 12,
    fundingChance: 92,
    dynasty: "Santos Dynasty",
  },
  {
    name: "Pedro Reyes",
    position: "Congressman",
    connections: 6,
    fundingChance: 78,
    dynasty: "Reyes Political Family",
  },
]

export function ConnectionNetwork({ location }: ConnectionNetworkProps) {
  return (
    <Card className="border-border bg-card">
      <CardHeader>
        <div className="flex items-center gap-2">
          <Network className="w-5 h-5 text-primary" />
          <CardTitle>Political Dynasty Network</CardTitle>
        </div>
        <CardDescription>
          Connection analysis for <span className="font-semibold text-foreground">{location}</span>
        </CardDescription>
      </CardHeader>
      <CardContent className="space-y-4">
        <div className="grid gap-4">
          {mockConnections.map((person, index) => (
            <div
              key={index}
              className="flex flex-col sm:flex-row sm:items-center justify-between gap-4 p-4 rounded-lg bg-secondary/50 border border-border"
            >
              <div className="space-y-2 flex-1">
                <div className="flex items-center gap-2 flex-wrap">
                  <h4 className="font-semibold text-lg">{person.name}</h4>
                  <Badge variant="outline" className="text-xs">
                    {person.position}
                  </Badge>
                </div>
                <p className="text-sm text-muted-foreground">{person.dynasty}</p>
                <div className="flex items-center gap-4 text-sm">
                  <span className="text-muted-foreground">
                    <span className="font-semibold text-foreground">{person.connections}</span> direct connections
                  </span>
                </div>
              </div>
              <div className="flex items-center gap-2 sm:flex-col sm:items-end">
                <TrendingUp className="w-4 h-4 text-accent" />
                <div className="text-right">
                  <div className="text-2xl font-bold text-accent">{person.fundingChance}%</div>
                  <div className="text-xs text-muted-foreground">Funding chance</div>
                </div>
              </div>
            </div>
          ))}
        </div>

        <div className="pt-4 border-t border-border">
          <p className="text-sm text-muted-foreground leading-relaxed">
            <span className="font-semibold text-foreground">Note:</span> Higher connection counts indicate stronger
            political dynasty ties, which correlate with increased chances of receiving government project funding.
          </p>
        </div>
      </CardContent>
    </Card>
  )
}
