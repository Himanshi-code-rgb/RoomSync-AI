"use client";

import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Heart, Mic, Brain, Shield, Users, Zap } from "lucide-react";

export default function About() {
  const features = [
    {
      icon: Mic,
      title: "Voice Survey",
      description: "Interactive voice-based personality assessment for accurate matching",
    },
    {
      icon: Brain,
      title: "AI-Powered Matching",
      description: "Advanced algorithms analyze compatibility across multiple dimensions",
    },
    {
      icon: Heart,
      title: "Compatibility Scoring",
      description: "Detailed breakdown of personality, lifestyle, and preference compatibility",
    },
    {
      icon: Shield,
      title: "Safe & Secure",
      description: "Privacy-focused design with secure data handling",
    },
    {
      icon: Users,
      title: "Community Focused",
      description: "Designed specifically for women's co-living spaces",
    },
    {
      icon: Zap,
      title: "Real-time Results",
      description: "Instant matching with immediate feedback and actions",
    },
  ];

  const techStack = [
    "Next.js 14", "React", "TypeScript", "Tailwind CSS", "shadcn/ui",
    "FastAPI", "Python", "PostgreSQL", "AI/ML", "Voice Processing"
  ];

  return (
    <div className="max-w-6xl mx-auto space-y-8">
      {/* Hero Section */}
      <div className="text-center space-y-4">
        <h1 className="text-4xl font-bold bg-gradient-to-r from-pink-500 to-cyan-500 bg-clip-text text-transparent">
          About Our Roommate Matching System
        </h1>
        <p className="text-xl text-gray-600 max-w-3xl mx-auto">
                     We&apos;re revolutionizing how women find compatible roommates using cutting-edge AI technology 
           and voice-based personality assessment.
        </p>
      </div>

      {/* Mission Statement */}
      <Card>
        <CardHeader>
          <CardTitle>Our Mission</CardTitle>
          <CardDescription>
            Creating meaningful connections through intelligent matching
          </CardDescription>
        </CardHeader>
        <CardContent>
          <p className="text-gray-700 leading-relaxed">
                         Our AI-powered roommate matching system is designed specifically for women&apos;s co-living spaces, 
             combining advanced machine learning algorithms with voice-based personality assessment to create 
             the most compatible roommate matches. We believe that the right living environment can significantly 
             impact your well-being, productivity, and overall happiness.
          </p>
        </CardContent>
      </Card>

      {/* Features Grid */}
      <div>
        <h2 className="text-2xl font-bold text-center mb-6">Key Features</h2>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {features.map((feature, index) => (
            <Card key={index} className="hover:shadow-lg transition-shadow">
              <CardHeader>
                <div className="flex items-center gap-3">
                  <div className="p-2 bg-gradient-to-r from-pink-100 to-cyan-100 rounded-lg">
                    <feature.icon className="h-5 w-5 text-pink-600" />
                  </div>
                  <CardTitle className="text-lg">{feature.title}</CardTitle>
                </div>
              </CardHeader>
              <CardContent>
                <p className="text-gray-600">{feature.description}</p>
              </CardContent>
            </Card>
          ))}
        </div>
      </div>

      {/* How It Works */}
      <Card>
        <CardHeader>
          <CardTitle>How It Works</CardTitle>
          <CardDescription>
            Simple steps to find your perfect roommate
          </CardDescription>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
            <div className="text-center space-y-3">
              <div className="w-12 h-12 bg-pink-100 rounded-full flex items-center justify-center mx-auto">
                <span className="text-pink-600 font-bold">1</span>
              </div>
              <h3 className="font-semibold">Create Your Profile</h3>
              <p className="text-sm text-gray-600">
                Complete our voice survey and provide your preferences to build your unique profile
              </p>
            </div>
            <div className="text-center space-y-3">
              <div className="w-12 h-12 bg-cyan-100 rounded-full flex items-center justify-center mx-auto">
                <span className="text-cyan-600 font-bold">2</span>
              </div>
              <h3 className="font-semibold">AI Matching</h3>
              <p className="text-sm text-gray-600">
                Our AI analyzes compatibility across personality, lifestyle, and preferences
              </p>
            </div>
            <div className="text-center space-y-3">
              <div className="w-12 h-12 bg-green-100 rounded-full flex items-center justify-center mx-auto">
                <span className="text-green-600 font-bold">3</span>
              </div>
              <h3 className="font-semibold">Connect & Meet</h3>
              <p className="text-sm text-gray-600">
                Review your matches, accept or decline, and start your roommate journey
              </p>
            </div>
          </div>
        </CardContent>
      </Card>

      {/* Technology Stack */}
      <Card>
        <CardHeader>
          <CardTitle>Technology Stack</CardTitle>
          <CardDescription>
            Built with modern, reliable technologies
          </CardDescription>
        </CardHeader>
        <CardContent>
          <div className="flex flex-wrap gap-2">
            {techStack.map((tech, index) => (
              <Badge key={index} variant="outline" className="text-sm">
                {tech}
              </Badge>
            ))}
          </div>
        </CardContent>
      </Card>

      {/* Privacy & Security */}
      <Card>
        <CardHeader>
          <CardTitle>Privacy & Security</CardTitle>
          <CardDescription>
            Your data is safe with us
          </CardDescription>
        </CardHeader>
        <CardContent className="space-y-4">
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div>
              <h4 className="font-semibold mb-2">Data Protection</h4>
              <p className="text-sm text-gray-600">
                All personal information is encrypted and stored securely. We never share your data 
                with third parties without your explicit consent.
              </p>
            </div>
            <div>
              <h4 className="font-semibold mb-2">Voice Privacy</h4>
              <p className="text-sm text-gray-600">
                Voice recordings are processed securely and deleted after analysis. We use advanced 
                privacy-preserving techniques to protect your voice data.
              </p>
            </div>
          </div>
        </CardContent>
      </Card>

      {/* Contact & Support */}
      <Card>
        <CardHeader>
          <CardTitle>Get in Touch</CardTitle>
          <CardDescription>
            We&apos;re here to help you find your perfect roommate
          </CardDescription>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div>
              <h4 className="font-semibold mb-2">Support</h4>
              <p className="text-sm text-gray-600 mb-2">
                Need help with your profile or matching process?
              </p>
              <p className="text-sm text-gray-600">
                Email: support@roommatematcher.com
              </p>
            </div>
            <div>
              <h4 className="font-semibold mb-2">Feedback</h4>
              <p className="text-sm text-gray-600 mb-2">
                We&apos;d love to hear about your experience!
              </p>
              <p className="text-sm text-gray-600">
                Email: feedback@roommatematcher.com
              </p>
            </div>
          </div>
        </CardContent>
      </Card>

      {/* Footer */}
      <div className="text-center py-8 border-t">
        <p className="text-gray-500">
          Built with ❤️ for women&apos;s co-living spaces
        </p>
        <p className="text-sm text-gray-400 mt-2">
          © 2024 AI-Powered Roommate Matching System. All rights reserved.
        </p>
      </div>
    </div>
  );
} 