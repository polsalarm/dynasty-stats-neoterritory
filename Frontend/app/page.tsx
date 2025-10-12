import Link from "next/link"
import { Button } from "@/components/ui/button"
import { Card, CardContent } from "@/components/ui/card"
import { BarChart3, Network, TrendingUp, Users } from "lucide-react"

export default function HomePage() {
  return (
    <main className="min-h-screen">
      {/* Hero Section */}
      <section className="container mx-auto px-4 py-20 md:py-32">
        <div className="max-w-4xl mx-auto text-center space-y-6">
          <h1 className="text-4xl md:text-6xl font-bold tracking-tight text-balance">
            Track Political Dynasties and Government Projects
          </h1>
          <p className="text-xl text-muted-foreground leading-relaxed text-pretty max-w-2xl mx-auto">
            A civic transparency platform that visualizes political connections and their impact on government funding
            allocation
          </p>
          <div className="flex flex-col sm:flex-row gap-4 justify-center pt-4">
            <Button asChild size="lg" className="text-base">
              <Link href="/stats">Explore Statistics</Link>
            </Button>
            <Button asChild size="lg" variant="outline" className="text-base bg-transparent">
              <Link href="/ranking">View Rankings</Link>
            </Button>
          </div>
        </div>
      </section>

      {/* Features Section */}
      <section className="container mx-auto px-4 py-16">
        <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-6">
          <Card className="border-border bg-card">
            <CardContent className="pt-6 space-y-4">
              <div className="w-12 h-12 rounded-lg bg-primary/10 flex items-center justify-center">
                <Network className="w-6 h-6 text-primary" />
              </div>
              <h3 className="text-xl font-semibold">Connection Analysis</h3>
              <p className="text-muted-foreground leading-relaxed">
                Visualize political dynasty networks and their direct connections to government funding
              </p>
            </CardContent>
          </Card>

          <Card className="border-border bg-card">
            <CardContent className="pt-6 space-y-4">
              <div className="w-12 h-12 rounded-lg bg-accent/10 flex items-center justify-center">
                <BarChart3 className="w-6 h-6 text-accent" />
              </div>
              <h3 className="text-xl font-semibold">Statistical Insights</h3>
              <p className="text-muted-foreground leading-relaxed">
                Access comprehensive statistics and histograms showing project allocations by location
              </p>
            </CardContent>
          </Card>

          <Card className="border-border bg-card">
            <CardContent className="pt-6 space-y-4">
              <div className="w-12 h-12 rounded-lg bg-chart-3/10 flex items-center justify-center">
                <TrendingUp className="w-6 h-6 text-chart-3" />
              </div>
              <h3 className="text-xl font-semibold">Rankings</h3>
              <p className="text-muted-foreground leading-relaxed">
                View ratings and rankings of political figures based on project involvement
              </p>
            </CardContent>
          </Card>

          <Card className="border-border bg-card">
            <CardContent className="pt-6 space-y-4">
              <div className="w-12 h-12 rounded-lg bg-chart-4/10 flex items-center justify-center">
                <Users className="w-6 h-6 text-chart-4" />
              </div>
              <h3 className="text-xl font-semibold">Transparency</h3>
              <p className="text-muted-foreground leading-relaxed">
                Promote civic awareness through accessible data visualization and analysis
              </p>
            </CardContent>
          </Card>
        </div>
      </section>

      {/* CTA Section */}
      <section className="container mx-auto px-4 py-16">
        <Card className="border-border bg-card">
          <CardContent className="py-12 text-center space-y-6">
            <h2 className="text-3xl md:text-4xl font-bold text-balance">Understand Political Connections</h2>
            <p className="text-lg text-muted-foreground max-w-2xl mx-auto leading-relaxed">
              Discover how political dynasties influence government project allocations in your area. Our platform
              provides data-driven insights into funding patterns and political networks.
            </p>
            <Button asChild size="lg" className="text-base">
              <Link href="/stats">Get Started</Link>
            </Button>
          </CardContent>
        </Card>
      </section>
    </main>
  )
}
