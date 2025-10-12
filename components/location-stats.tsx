"use client"

import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { BarChart3 } from "lucide-react"
import { Bar, BarChart, CartesianGrid, ResponsiveContainer, XAxis, YAxis } from "recharts"
import { ChartContainer, ChartTooltip, ChartTooltipContent } from "@/components/ui/chart"

interface LocationStatsProps {
  location: string
}

// Mock data - in a real app, this would come from your JSON files
const mockData = [
  { category: "Infrastructure", amount: 45000000, projects: 12 },
  { category: "Education", amount: 28000000, projects: 8 },
  { category: "Healthcare", amount: 35000000, projects: 10 },
  { category: "Agriculture", amount: 18000000, projects: 6 },
  { category: "Social Services", amount: 22000000, projects: 9 },
]

export function LocationStats({ location }: LocationStatsProps) {
  return (
    <Card className="border-border bg-card">
      <CardHeader>
        <div className="flex items-center gap-2">
          <BarChart3 className="w-5 h-5 text-accent" />
          <CardTitle>Project Funding Distribution</CardTitle>
        </div>
        <CardDescription>
          Government project allocations in <span className="font-semibold text-foreground">{location}</span>
        </CardDescription>
      </CardHeader>
      <CardContent>
        <ChartContainer
          config={{
            amount: {
              label: "Funding Amount",
              color: "hsl(var(--chart-1))",
            },
          }}
          className="h-[400px]"
        >
          <ResponsiveContainer width="100%" height="100%">
            <BarChart data={mockData}>
              <CartesianGrid strokeDasharray="3 3" className="stroke-muted" />
              <XAxis dataKey="category" className="text-xs" tick={{ fill: "hsl(var(--muted-foreground))" }} />
              <YAxis className="text-xs" tick={{ fill: "hsl(var(--muted-foreground))" }} />
              <ChartTooltip content={<ChartTooltipContent />} />
              <Bar dataKey="amount" fill="hsl(var(--chart-1))" radius={[8, 8, 0, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </ChartContainer>

        <div className="grid grid-cols-2 md:grid-cols-5 gap-4 mt-6">
          {mockData.map((item, index) => (
            <div key={index} className="space-y-1">
              <p className="text-sm font-medium">{item.category}</p>
              <p className="text-2xl font-bold text-accent">
                ₱{(item.amount / 1000000).toFixed(1)}
                <span className="text-sm text-muted-foreground">M</span>
              </p>
              <p className="text-xs text-muted-foreground">{item.projects} projects</p>
            </div>
          ))}
        </div>
      </CardContent>
    </Card>
  )
}
