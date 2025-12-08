param name string
param image string
param environmentId string
param secrets array
param envVars array

resource ca 'Microsoft.App/containerApps@2023-05-01' = {
  name: name
  location: resourceGroup().location
  properties: {
    environmentId: environmentId
    configuration: {
      activeRevisionsMode: 'single'
      ingress: { external: true, targetPort: 8080 }
      secrets: secrets
    }
    template: {
      containers: [
        {
          name: 'agent'
          image: image
          env: envVars
          resources: { cpu: 1.0, memory: '2Gi' }
        }
      ]
    }
  }
}
