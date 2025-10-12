import { Card, CardContent } from "@/components/ui/card"
import { Target, Eye, Users, Database, Shield, TrendingUp } from "lucide-react"

export default function AboutPage() {
  return (
    <main className="min-h-screen py-12">
      <div className="container mx-auto px-4 space-y-16">
        {/* Hero Section */}
        <div className="max-w-4xl mx-auto text-center space-y-6">
          <h1 className="text-4xl md:text-6xl font-bold tracking-tight text-balance">About Dynasty Tracker</h1>
          <p className="text-xl text-muted-foreground leading-relaxed text-pretty">
            Promoting transparency and accountability in government through data-driven insights into political
            connections and project allocations
          </p>
        </div>

        {/* Mission & Vision */}
        <div className="grid md:grid-cols-2 gap-8 max-w-5xl mx-auto">
          <Card className="border-border bg-card">
            <CardContent className="pt-6 space-y-4">
              <div className="w-12 h-12 rounded-lg bg-primary/10 flex items-center justify-center">
                <Target className="w-6 h-6 text-primary" />
              </div>
              <h2 className="text-2xl font-bold">Our Mission</h2>
              <p className="text-muted-foreground leading-relaxed">
                To empower citizens with accessible, data-driven insights into political dynasty networks and their
                influence on government project allocations. We believe transparency is essential for democratic
                accountability and informed civic participation.
              </p>
            </CardContent>
          </Card>

          <Card className="border-border bg-card">
            <CardContent className="pt-6 space-y-4">
              <div className="w-12 h-12 rounded-lg bg-accent/10 flex items-center justify-center">
                <Eye className="w-6 h-6 text-accent" />
              </div>
              <h2 className="text-2xl font-bold">Our Vision</h2>
              <p className="text-muted-foreground leading-relaxed">
                A society where government decisions are transparent, accountable, and free from undue influence. We
                envision a future where citizens can easily understand and monitor how public resources are allocated
                and who benefits from them.
              </p>
            </CardContent>
          </Card>
        </div>

        {/* What We Do */}
        <div className="space-y-8 max-w-5xl mx-auto">
          <div className="text-center space-y-4">
            <h2 className="text-3xl md:text-4xl font-bold">What We Do</h2>
            <p className="text-lg text-muted-foreground max-w-3xl mx-auto leading-relaxed">
              Dynasty Tracker analyzes and visualizes political connections and their correlation with government
              project funding
            </p>
          </div>

          <div className="grid md:grid-cols-3 gap-6">
            <Card className="border-border bg-card">
              <CardContent className="pt-6 space-y-4">
                <div className="w-12 h-12 rounded-lg bg-chart-1/10 flex items-center justify-center">
                  <Database className="w-6 h-6 text-chart-1" />
                </div>
                <h3 className="text-xl font-semibold">Data Collection</h3>
                <p className="text-sm text-muted-foreground leading-relaxed">
                  We aggregate public data on government projects, political affiliations, and funding allocations from
                  official sources to create comprehensive datasets.
                </p>
              </CardContent>
            </Card>

            <Card className="border-border bg-card">
              <CardContent className="pt-6 space-y-4">
                <div className="w-12 h-12 rounded-lg bg-chart-2/10 flex items-center justify-center">
                  <TrendingUp className="w-6 h-6 text-chart-2" />
                </div>
                <h3 className="text-xl font-semibold">Analysis & Insights</h3>
                <p className="text-sm text-muted-foreground leading-relaxed">
                  Our platform analyzes patterns in project allocations, identifying correlations between political
                  dynasty connections and funding distribution.
                </p>
              </CardContent>
            </Card>

            <Card className="border-border bg-card">
              <CardContent className="pt-6 space-y-4">
                <div className="w-12 h-12 rounded-lg bg-chart-3/10 flex items-center justify-center">
                  <Users className="w-6 h-6 text-chart-3" />
                </div>
                <h3 className="text-xl font-semibold">Public Access</h3>
                <p className="text-sm text-muted-foreground leading-relaxed">
                  We make complex political and financial data accessible through intuitive visualizations and
                  user-friendly interfaces for all citizens.
                </p>
              </CardContent>
            </Card>
          </div>
        </div>

        {/* Why It Matters */}
        <div className="max-w-4xl mx-auto space-y-8">
          <div className="text-center space-y-4">
            <h2 className="text-3xl md:text-4xl font-bold">Why It Matters</h2>
          </div>

          <Card className="border-border bg-card">
            <CardContent className="pt-8 space-y-6">
              <div className="space-y-4">
                <div className="flex gap-4">
                  <div className="w-8 h-8 rounded-full bg-primary/10 flex items-center justify-center shrink-0 mt-1">
                    <span className="text-primary font-bold">1</span>
                  </div>
                  <div className="space-y-2">
                    <h3 className="text-lg font-semibold">Transparency Promotes Accountability</h3>
                    <p className="text-muted-foreground leading-relaxed">
                      When citizens can see how government resources are allocated and who benefits, officials are more
                      likely to act in the public interest rather than personal or family gain.
                    </p>
                  </div>
                </div>

                <div className="flex gap-4">
                  <div className="w-8 h-8 rounded-full bg-accent/10 flex items-center justify-center shrink-0 mt-1">
                    <span className="text-accent font-bold">2</span>
                  </div>
                  <div className="space-y-2">
                    <h3 className="text-lg font-semibold">Political Dynasties Affect Resource Distribution</h3>
                    <p className="text-muted-foreground leading-relaxed">
                      Research shows that areas with strong political dynasties often see concentrated project funding
                      that may not align with actual community needs or equitable distribution.
                    </p>
                  </div>
                </div>

                <div className="flex gap-4">
                  <div className="w-8 h-8 rounded-full bg-chart-3/10 flex items-center justify-center shrink-0 mt-1">
                    <span className="text-chart-3 font-bold">3</span>
                  </div>
                  <div className="space-y-2">
                    <h3 className="text-lg font-semibold">Informed Citizens Make Better Decisions</h3>
                    <p className="text-muted-foreground leading-relaxed">
                      Access to clear, factual information about political connections and funding patterns empowers
                      voters to make more informed choices during elections.
                    </p>
                  </div>
                </div>
              </div>
            </CardContent>
          </Card>
        </div>

        {/* Data Sources & Methodology */}
        <div className="max-w-4xl mx-auto space-y-8">
          <div className="text-center space-y-4">
            <h2 className="text-3xl md:text-4xl font-bold">Data Sources & Methodology</h2>
          </div>

          <Card className="border-border bg-card">
            <CardContent className="pt-8 space-y-6">
              <div className="space-y-4">
                <div className="flex items-start gap-3">
                  <Shield className="w-5 h-5 text-primary shrink-0 mt-1" />
                  <div className="space-y-2">
                    <h3 className="font-semibold">Official Government Records</h3>
                    <p className="text-sm text-muted-foreground leading-relaxed">
                      All project and funding data is sourced from official government databases, budget documents, and
                      public procurement records.
                    </p>
                  </div>
                </div>

                <div className="flex items-start gap-3">
                  <Shield className="w-5 h-5 text-primary shrink-0 mt-1" />
                  <div className="space-y-2">
                    <h3 className="font-semibold">Political Affiliation Data</h3>
                    <p className="text-sm text-muted-foreground leading-relaxed">
                      Political connections and family relationships are documented from public records, official
                      declarations, and verified news sources.
                    </p>
                  </div>
                </div>

                <div className="flex items-start gap-3">
                  <Shield className="w-5 h-5 text-primary shrink-0 mt-1" />
                  <div className="space-y-2">
                    <h3 className="font-semibold">Statistical Analysis</h3>
                    <p className="text-sm text-muted-foreground leading-relaxed">
                      Our correlation analysis uses standard statistical methods to identify patterns between political
                      connections and project allocations, without implying causation.
                    </p>
                  </div>
                </div>
              </div>

              <div className="pt-4 border-t border-border">
                <p className="text-sm text-muted-foreground leading-relaxed">
                  <span className="font-semibold text-foreground">Disclaimer:</span> This platform presents data
                  correlations and patterns for informational purposes. The presence of connections does not necessarily
                  indicate impropriety, and all data should be interpreted within proper context.
                </p>
              </div>
            </CardContent>
          </Card>
        </div>

        {/* Contact/Contribute */}
        <div className="max-w-3xl mx-auto text-center space-y-6">
          <h2 className="text-3xl md:text-4xl font-bold">Get Involved</h2>
          <Card className="border-border bg-card">
            <CardContent className="py-12 space-y-4">
              <p className="text-lg text-muted-foreground leading-relaxed">
                Dynasty Tracker is committed to continuous improvement and accuracy. If you have suggestions, data
                corrections, or would like to contribute to this civic transparency initiative, we welcome your
                participation.
              </p>
              <p className="text-sm text-muted-foreground">
                Together, we can build a more transparent and accountable government.
              </p>
            </CardContent>
          </Card>
        </div>
      </div>
    </main>
  )
}
