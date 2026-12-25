/** @jsxImportSource @mana-sdk/widget */
// Multi-size Home Screen widget using Mana-aligned SwiftUI components (gradients, Gauge, Chart).
// May ask for: Nothing.

import { extension, device } from 'cove';
import { VStack, HStack, ZStack, Text, Symbol, Gauge, Chart, LinearGradient, GradientStop, Spacer } from '@mana-sdk/widget';

const info = await device.deviceInfo.getInfo();
const battery = Math.round(((info.batteryLevel ?? 0.8) < 0 ? 0.8 : info.batteryLevel) * 100);
const weekly = [
  { label: 'M', value: 42 },
  { label: 'T', value: 68 },
  { label: 'W', value: 55 },
  { label: 'T', value: 84 },
  { label: 'F', value: 73 },
  { label: 'S', value: 91 },
  { label: 'S', value: 64 },
];

await extension.widget.set({
  id: 'cove-dashboard',
  spec: {
    containerBackground: '#0E1726',
    small: (
      <ZStack>
        <LinearGradient startPoint="topLeading" endPoint="bottomTrailing">
          <GradientStop color="#0E1726" location={0} />
          <GradientStop color="#1B2D4F" location={1} />
        </LinearGradient>
        <VStack alignment="leading" spacing={8} padding={14}>
          <HStack spacing={6}>
            <Symbol name="bolt.fill" size={16} color="#38BDF8" />
            <Text size={13} weight="semibold" color="#94A3B8">Device</Text>
          </HStack>
          <Spacer />
          <Gauge value={battery} min={0} max={100} label={`${battery}%`} tint="#38BDF8" />
          <Text size={12} color="#CBD5E1">{info.model || 'iPhone'}</Text>
        </VStack>
      </ZStack>
    ),
    medium: (
      <ZStack>
        <LinearGradient startPoint="topLeading" endPoint="bottomTrailing">
          <GradientStop color="#0E1726" location={0} />
          <GradientStop color="#1B2D4F" location={1} />
        </LinearGradient>
        <HStack spacing={14} padding={14}>
          <VStack alignment="leading" spacing={6}>
            <Text size={15} weight="bold" color="#FFFFFF">Weekly Pulse</Text>
            <Text size={12} color="#94A3B8">Battery {battery}%</Text>
            <Spacer />
            <Gauge value={battery} min={0} max={100} label={`${battery}%`} tint="#38BDF8" />
          </VStack>
          <Chart chartType="bar" xLabels={weekly.map(day => day.label)} yValues={weekly.map(day => day.value)} tint="#38BDF8" />
        </HStack>
      </ZStack>
    ),
  },
});

console.log('Updated widget "cove-dashboard". Add the "Cove Script" widget on your Home Screen.');
