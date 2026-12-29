// react-color ships without TypeScript types
declare module 'react-color' {
  import * as React from 'react';
  export interface ColorResult {
    hex: string;
    rgb: { r: number; g: number; b: number; a?: number };
    hsl: { h: number; s: number; l: number; a?: number };
  }
  export const ChromePicker: React.ComponentType<any>;
  export const SketchPicker: React.ComponentType<any>;
  export const BlockPicker: React.ComponentType<any>;
  export const CompactPicker: React.ComponentType<any>;
  export const TwitterPicker: React.ComponentType<any>;
  export const SwatchesPicker: React.ComponentType<any>;
  export const PhotoshopPicker: React.ComponentType<any>;
}
