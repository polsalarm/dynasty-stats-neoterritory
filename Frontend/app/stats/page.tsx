"use client"

import type React from "react"

import { useEffect, useState } from "react"
import { fetchPoliticians } from "@/lib/fetchData"
import { Select, SelectItem } from "@/components/ui/select"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
// using native select for locations
import { Button } from "@/components/ui/button"
import { Label } from "@/components/ui/label"
import { Search } from "lucide-react"
import { LocationStats } from "@/components/location-stats"
import { ConnectionNetwork } from "@/components/connection-network"
import { ProjectsList } from "@/components/projects-list"

export default function StatsPage() {
  const [location, setLocation] = useState("")
  const [searchedLocation, setSearchedLocation] = useState("")
  const [locations, setLocations] = useState<string[]>([])

  useEffect(() => {
    fetchPoliticians().then(list => {
      const districts = Array.from(new Set((list || []).map((p: any) => p.district).filter(Boolean)))
      setLocations(districts.sort())
      if (districts.length > 0 && !location) {
        setLocation(districts[0])
      }
    })
  }, [])

  const handleSearch = (e: React.FormEvent) => {
    e.preventDefault()
    setSearchedLocation(location)
  }

  return (
    <main className="min-h-screen py-12">
      <div className="container mx-auto px-4 space-y-8">
        {/* Header */}
        <div className="space-y-4">
          <h1 className="text-4xl md:text-5xl font-bold tracking-tight">Statistics Dashboard</h1>
          <p className="text-xl text-muted-foreground leading-relaxed max-w-3xl">
            Analyze political dynasty connections and government project allocations by location
          </p>
        </div>

        {/* Location Search */}
        <Card className="border-border bg-card">
          <CardHeader>
            <CardTitle>Search by Location</CardTitle>
            <CardDescription>Select a location to view political connections and project data</CardDescription>
          </CardHeader>
          <CardContent>
            <form onSubmit={handleSearch} className="flex flex-col sm:flex-row gap-4">
              <div className="flex-1 space-y-2">
                <Label htmlFor="location" className="sr-only">
                  Location
                </Label>
                <Select id="location" value={location} onChange={(e) => setLocation(e.target.value)}>
                  <SelectItem value="">Select a location</SelectItem>
                  {locations.map((loc) => (
                    <SelectItem key={loc} value={loc}>{loc}</SelectItem>
                  ))}
                </Select>
              </div>
              <Button type="submit" size="lg" className="sm:w-auto">
                <Search className="w-4 h-4 mr-2" />
                Search
              </Button>
            </form>
          </CardContent>
        </Card>

        {/* Results */}
        {searchedLocation && (
          <div className="space-y-8">
            {/* Connection Network */}
            <ConnectionNetwork location={searchedLocation} />

            {/* Statistics Overview */}
            <LocationStats location={searchedLocation} />

            {/* Projects List */}
            <ProjectsList location={searchedLocation} />
          </div>
        )}

        {/* Empty State */}
        {!searchedLocation && (
          <Card className="border-border bg-card border-dashed">
            <CardContent className="py-16 text-center space-y-4">
              <div className="w-16 h-16 rounded-full bg-muted mx-auto flex items-center justify-center">
                <Search className="w-8 h-8 text-muted-foreground" />
              </div>
              <div className="space-y-2">
                <h3 className="text-xl font-semibold">No Location Selected</h3>
                <p className="text-muted-foreground max-w-md mx-auto">
                  Enter a location above to view political dynasty connections and government project statistics
                </p>
              </div>
            </CardContent>
          </Card>
        )}
      </div>
    </main>
  )
}
