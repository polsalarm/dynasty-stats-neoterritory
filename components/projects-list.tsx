"use client"

import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Badge } from "@/components/ui/badge"
import { FileText, User, Users } from "lucide-react"

interface ProjectsListProps {
  location: string
}

// Mock data - in a real app, this would come from your JSON files
const mockProjects = [
  {
    name: "Metro Highway Expansion Project",
    creator: "Juan Dela Cruz",
    affiliation: "Dela Cruz Family",
    budget: 45000000,
    status: "Ongoing",
    category: "Infrastructure",
  },
  {
    name: "Public School Modernization Program",
    creator: "Maria Santos",
    affiliation: "Santos Dynasty",
    budget: 28000000,
    status: "Completed",
    category: "Education",
  },
  {
    name: "Community Health Center Construction",
    creator: "Pedro Reyes",
    affiliation: "Reyes Political Family",
    budget: 15000000,
    status: "Planning",
    category: "Healthcare",
  },
  {
    name: "Agricultural Support Initiative",
    creator: "Juan Dela Cruz",
    affiliation: "Dela Cruz Family",
    budget: 12000000,
    status: "Ongoing",
    category: "Agriculture",
  },
]

export function ProjectsList({ location }: ProjectsListProps) {
  return (
    <Card className="border-border bg-card">
      <CardHeader>
        <div className="flex items-center gap-2">
          <FileText className="w-5 h-5 text-chart-3" />
          <CardTitle>Government Projects</CardTitle>
        </div>
        <CardDescription>
          Projects allocated in <span className="font-semibold text-foreground">{location}</span>
        </CardDescription>
      </CardHeader>
      <CardContent>
        <div className="space-y-4">
          {mockProjects.map((project, index) => (
            <div key={index} className="p-4 rounded-lg bg-secondary/30 border border-border space-y-3">
              <div className="flex flex-col sm:flex-row sm:items-start justify-between gap-3">
                <div className="space-y-2 flex-1">
                  <div className="flex items-start gap-2 flex-wrap">
                    <h4 className="font-semibold text-lg leading-tight">{project.name}</h4>
                    <Badge variant="secondary" className="text-xs">
                      {project.category}
                    </Badge>
                  </div>
                  <div className="flex flex-col gap-2 text-sm">
                    <div className="flex items-center gap-2 text-muted-foreground">
                      <User className="w-4 h-4" />
                      <span>
                        Created by <span className="font-medium text-foreground">{project.creator}</span>
                      </span>
                    </div>
                    <div className="flex items-center gap-2 text-muted-foreground">
                      <Users className="w-4 h-4" />
                      <span>
                        Affiliated with <span className="font-medium text-foreground">{project.affiliation}</span>
                      </span>
                    </div>
                  </div>
                </div>
                <div className="flex sm:flex-col gap-3 sm:items-end">
                  <div className="text-right">
                    <div className="text-xl font-bold text-primary">₱{(project.budget / 1000000).toFixed(1)}M</div>
                    <div className="text-xs text-muted-foreground">Budget</div>
                  </div>
                  <Badge
                    variant={
                      project.status === "Completed"
                        ? "default"
                        : project.status === "Ongoing"
                          ? "secondary"
                          : "outline"
                    }
                    className="self-start sm:self-end"
                  >
                    {project.status}
                  </Badge>
                </div>
              </div>
            </div>
          ))}
        </div>
      </CardContent>
    </Card>
  )
}
